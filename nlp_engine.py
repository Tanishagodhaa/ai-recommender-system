"""
NLP-powered similarity search engine using TF-IDF and semantic matching.
"""
import numpy as np
from typing import List, Dict, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity as sklearn_cosine_similarity
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string


class NLPEngine:
    """Handles NLP operations for content similarity."""
    
    def __init__(self, model_name: str = 'tfidf'):
        """
        Initialize the NLP engine.
        
        Args:
            model_name: Model type (using TF-IDF for efficiency)
        """
        print(f"Initializing NLP engine with {model_name}...")
        self.vectorizer = TfidfVectorizer(max_features=500, stop_words='english', ngram_range=(1, 2))
        self._ensure_nltk_data()
        self.stop_words = set(stopwords.words('english'))
        self._corpus_fitted = False
        self._corpus_texts = []
    
    def _ensure_nltk_data(self):
        """Download required NLTK data if not present."""
        try:
            nltk.data.find('tokenizers/punkt')
            nltk.data.find('corpora/stopwords')
            nltk.data.find('corpora/wordnet')
        except LookupError:
            print("Downloading NLTK data...")
            nltk.download('punkt', quiet=True)
            nltk.download('stopwords', quiet=True)
            nltk.download('wordnet', quiet=True)
    
    def preprocess_text(self, text: str) -> str:
        """
        Preprocess text by removing stopwords and punctuation.
        
        Args:
            text: Input text
            
        Returns:
            Cleaned text
        """
        # Convert to lowercase
        text = text.lower()
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove punctuation and stopwords
        tokens = [
            token for token in tokens 
            if token not in string.punctuation and token not in self.stop_words
        ]
        
        return ' '.join(tokens)
    
    def fit_corpus(self, texts: List[str]):
        """
        Fit the vectorizer on a corpus of texts.
        
        Args:
            texts: List of text documents
        """
        if not self._corpus_fitted and texts:
            self.vectorizer.fit(texts)
            self._corpus_fitted = True
            self._corpus_texts = texts
    
    def generate_embedding(self, text: str) -> np.ndarray:
        """
        Generate embedding vector for text using TF-IDF.
        
        Args:
            text: Input text
            
        Returns:
            Embedding vector
        """
        if not self._corpus_fitted:
            # Fit on single text if corpus not yet fitted
            self.vectorizer.fit([text])
            self._corpus_fitted = True
        
        embedding = self.vectorizer.transform([text]).toarray()[0]
        return embedding
    
    def generate_content_embedding(self, title: str, description: str, 
                                   genres: List[str], mood_tags: List[str]) -> np.ndarray:
        """
        Generate comprehensive embedding for content.
        
        Args:
            title: Content title
            description: Content description
            genres: List of genres
            mood_tags: List of mood tags
            
        Returns:
            Content embedding vector
        """
        # Combine all text features
        combined_text = f"{title}. {description}. Genres: {', '.join(genres)}. Mood: {', '.join(mood_tags)}."
        
        # Preprocess and generate embedding
        processed_text = self.preprocess_text(combined_text)
        return self.generate_embedding(processed_text)
    
    def cosine_similarity(self, vec1: np.ndarray, vec2: np.ndarray) -> float:
        """
        Calculate cosine similarity between two vectors.
        
        Args:
            vec1: First vector
            vec2: Second vector
            
        Returns:
            Similarity score (0-1)
        """
        dot_product = np.dot(vec1, vec2)
        norm_product = np.linalg.norm(vec1) * np.linalg.norm(vec2)
        
        if norm_product == 0:
            return 0.0
        
        return float(dot_product / norm_product)
    
    def find_similar(self, query_embedding: np.ndarray, 
                    candidate_embeddings: List[np.ndarray],
                    top_k: int = 5) -> List[Tuple[int, float]]:
        """
        Find most similar candidates to query.
        
        Args:
            query_embedding: Query embedding vector
            candidate_embeddings: List of candidate embeddings
            top_k: Number of top results to return
            
        Returns:
            List of (index, similarity_score) tuples
        """
        similarities = []
        
        for idx, candidate_emb in enumerate(candidate_embeddings):
            similarity = self.cosine_similarity(query_embedding, candidate_emb)
            similarities.append((idx, similarity))
        
        # Sort by similarity (descending)
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        return similarities[:top_k]
    
    def generate_user_profile_embedding(self, interests: List[str], 
                                       liked_content_texts: List[str]) -> np.ndarray:
        """
        Generate embedding representing user's preferences.
        
        Args:
            interests: List of user interest keywords
            liked_content_texts: Text descriptions of liked content
            
        Returns:
            User profile embedding
        """
        # Combine interests and liked content
        combined_text = f"Interests: {', '.join(interests)}. "
        
        if liked_content_texts:
            combined_text += "Likes content like: " + " ".join(liked_content_texts[:5])
        
        processed_text = self.preprocess_text(combined_text)
        return self.generate_embedding(processed_text)
    
    def mood_to_keywords(self, mood: str) -> List[str]:
        """
        Convert mood to related keywords for better matching.
        
        Args:
            mood: User's current mood
            
        Returns:
            List of related keywords
        """
        mood_mapping = {
            'happy': ['uplifting', 'cheerful', 'joyful', 'lighthearted', 'fun'],
            'sad': ['emotional', 'touching', 'melancholic', 'thoughtful', 'deep'],
            'excited': ['thrilling', 'action-packed', 'adventurous', 'intense', 'fast-paced'],
            'relaxed': ['calm', 'peaceful', 'gentle', 'slow-paced', 'soothing'],
            'curious': ['mysterious', 'intriguing', 'thought-provoking', 'complex', 'discovery'],
            'romantic': ['love', 'heartwarming', 'passionate', 'tender', 'intimate'],
            'scared': ['suspenseful', 'dark', 'mysterious', 'atmospheric', 'tense'],
            'motivated': ['inspiring', 'powerful', 'triumphant', 'ambitious', 'heroic']
        }
        
        mood_lower = mood.lower()
        return mood_mapping.get(mood_lower, [mood_lower])
