"""
Main recommendation system combining NLP, ratings, and user preferences.
"""
import numpy as np
from typing import List, Dict, Optional, Tuple
from models import Content, UserProfile, DataStore
from nlp_engine import NLPEngine


class RecommenderSystem:
    """AI-powered recommendation engine."""
    
    def __init__(self, data_store: Optional[DataStore] = None):
        """
        Initialize the recommendation system.
        
        Args:
            data_store: Optional existing data store
        """
        self.data_store = data_store or DataStore()
        self.nlp_engine = NLPEngine()
        self._embeddings_computed = False
    
    def add_user_interests(self, user_id: str, interests: List[str]):
        """
        Add or update user interests.
        
        Args:
            user_id: User identifier
            interests: List of interest keywords
        """
        user = self.data_store.add_user(user_id)
        user.interests = interests
    
    def add_rating(self, user_id: str, content_title: str, rating: float):
        """
        Add a user rating for content.
        
        Args:
            user_id: User identifier
            content_title: Title of the content
            rating: Rating value (0-5)
        """
        user = self.data_store.add_user(user_id)
        content = self.data_store.get_content_by_title(content_title)
        
        if content:
            user.add_rating(content.id, rating)
            # Update preferred genres based on highly-rated content
            if rating >= 4.0:
                for genre in content.genres:
                    if genre not in user.preferred_genres:
                        user.preferred_genres.append(genre)
        else:
            print(f"Warning: Content '{content_title}' not found")
    
    def compute_embeddings(self):
        """Compute embeddings for all content if not already done."""
        if self._embeddings_computed:
            return
        
        print("Computing content embeddings...")
        
        # Prepare all texts for fitting the vectorizer
        all_texts = []
        for content in self.data_store.get_all_content():
            combined_text = f"{content.title}. {content.description}. Genres: {', '.join(content.genres)}. Mood: {', '.join(content.mood_tags)}."
            processed_text = self.nlp_engine.preprocess_text(combined_text)
            all_texts.append(processed_text)
        
        # Fit the vectorizer on all content
        self.nlp_engine.fit_corpus(all_texts)
        
        # Generate embeddings for each content
        for i, content in enumerate(self.data_store.get_all_content()):
            if content.embedding is None:
                embedding = self.nlp_engine.vectorizer.transform([all_texts[i]]).toarray()[0]
                content.embedding = embedding.tolist()
        
        self._embeddings_computed = True
        print("Embeddings computed successfully!")
    
    def _get_user_profile_embedding(self, user: UserProfile) -> np.ndarray:
        """Generate embedding representing user's preferences."""
        # Get liked content
        liked_content_ids = user.get_liked_content()
        liked_texts = []
        
        for content_id in liked_content_ids[:5]:  # Limit to top 5
            content = self.data_store.get_content(content_id)
            if content:
                liked_texts.append(f"{content.title}. {content.description}")
        
        return self.nlp_engine.generate_user_profile_embedding(
            interests=user.interests,
            liked_content_texts=liked_texts
        )
    
    def _calculate_content_score(self, content: Content, user: UserProfile,
                                 mood: Optional[str] = None,
                                 user_embedding: Optional[np.ndarray] = None) -> float:
        """
        Calculate recommendation score for content.
        
        Args:
            content: Content to score
            user: User profile
            mood: Optional mood filter
            user_embedding: Pre-computed user embedding
            
        Returns:
            Recommendation score
        """
        score = 0.0
        
        # Skip already-rated content
        if content.id in user.ratings:
            return -1.0
        
        # 1. NLP Similarity Score (40% weight)
        if user_embedding is not None and content.embedding:
            content_emb = np.array(content.embedding)
            similarity = self.nlp_engine.cosine_similarity(user_embedding, content_emb)
            score += similarity * 0.4
        
        # 2. Genre Match Score (30% weight)
        genre_score = 0.0
        if user.preferred_genres:
            matching_genres = set(content.genres) & set(user.preferred_genres)
            genre_score = len(matching_genres) / max(len(user.preferred_genres), 1)
        score += genre_score * 0.3
        
        # 3. Mood Match Score (20% weight)
        if mood:
            mood_keywords = self.nlp_engine.mood_to_keywords(mood)
            mood_matches = sum(1 for tag in content.mood_tags if tag in mood_keywords)
            mood_score = min(mood_matches / max(len(mood_keywords), 1), 1.0)
            score += mood_score * 0.2
        
        # 4. Interest Keyword Match (10% weight)
        interest_score = 0.0
        if user.interests:
            content_text = f"{content.title} {content.description} {' '.join(content.genres)}".lower()
            matches = sum(1 for interest in user.interests if interest.lower() in content_text)
            interest_score = min(matches / max(len(user.interests), 1), 1.0)
        score += interest_score * 0.1
        
        return score
    
    def get_recommendations(self, user_id: str, 
                          content_type: Optional[str] = None,
                          mood: Optional[str] = None,
                          top_k: int = 5) -> List[Dict]:
        """
        Get personalized recommendations for a user.
        
        Args:
            user_id: User identifier
            content_type: Optional filter ('book' or 'movie')
            mood: Optional mood filter
            top_k: Number of recommendations to return
            
        Returns:
            List of recommended content with scores
        """
        # Ensure embeddings are computed
        self.compute_embeddings()
        
        # Get user profile
        user = self.data_store.get_user(user_id)
        if not user:
            print(f"User '{user_id}' not found. Creating new user.")
            user = self.data_store.add_user(user_id)
        
        # Generate user profile embedding
        user_embedding = self._get_user_profile_embedding(user)
        
        # Get all candidate content
        candidates = self.data_store.get_all_content(content_type)
        
        # Score each candidate
        scored_content = []
        for content in candidates:
            score = self._calculate_content_score(
                content=content,
                user=user,
                mood=mood,
                user_embedding=user_embedding
            )
            
            if score > 0:  # Exclude already-rated content
                scored_content.append((content, score))
        
        # Sort by score (descending)
        scored_content.sort(key=lambda x: x[1], reverse=True)
        
        # Format results
        recommendations = []
        for content, score in scored_content[:top_k]:
            recommendations.append({
                'title': content.title,
                'type': content.content_type,
                'genres': content.genres,
                'description': content.description,
                'author_director': content.author_director,
                'year': content.year,
                'mood_tags': content.mood_tags,
                'score': round(score, 3)
            })
        
        return recommendations
    
    def get_similar_content(self, content_title: str, top_k: int = 5) -> List[Dict]:
        """
        Find similar content to a given item.
        
        Args:
            content_title: Title of the content
            top_k: Number of similar items to return
            
        Returns:
            List of similar content
        """
        # Ensure embeddings are computed
        self.compute_embeddings()
        
        # Get the target content
        target_content = self.data_store.get_content_by_title(content_title)
        if not target_content or not target_content.embedding:
            return []
        
        target_emb = np.array(target_content.embedding)
        
        # Get all content of same type
        candidates = self.data_store.get_all_content(target_content.content_type)
        
        # Calculate similarities
        similar_items = []
        for content in candidates:
            if content.id != target_content.id and content.embedding:
                content_emb = np.array(content.embedding)
                similarity = self.nlp_engine.cosine_similarity(target_emb, content_emb)
                similar_items.append((content, similarity))
        
        # Sort by similarity
        similar_items.sort(key=lambda x: x[1], reverse=True)
        
        # Format results
        results = []
        for content, similarity in similar_items[:top_k]:
            results.append({
                'title': content.title,
                'type': content.content_type,
                'genres': content.genres,
                'description': content.description,
                'similarity': round(similarity, 3)
            })
        
        return results
    
    def get_user_stats(self, user_id: str) -> Dict:
        """
        Get statistics about a user's profile.
        
        Args:
            user_id: User identifier
            
        Returns:
            User statistics
        """
        user = self.data_store.get_user(user_id)
        if not user:
            return {}
        
        return {
            'user_id': user_id,
            'total_ratings': len(user.ratings),
            'average_rating': round(user.get_average_rating(), 2),
            'interests': user.interests,
            'preferred_genres': user.preferred_genres,
            'liked_content_count': len(user.get_liked_content())
        }
