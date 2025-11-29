"""
Data models for the recommendation system.
"""
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from datetime import datetime
import json


@dataclass
class Content:
    """Represents a book or movie."""
    id: str
    title: str
    content_type: str  # 'book' or 'movie'
    genres: List[str]
    description: str
    mood_tags: List[str]  # e.g., ['exciting', 'dark', 'uplifting']
    year: Optional[int] = None
    author_director: Optional[str] = None
    embedding: Optional[List[float]] = None  # NLP embedding vector
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            'id': self.id,
            'title': self.title,
            'content_type': self.content_type,
            'genres': self.genres,
            'description': self.description,
            'mood_tags': self.mood_tags,
            'year': self.year,
            'author_director': self.author_director
        }


@dataclass
class Rating:
    """Represents a user rating for content."""
    user_id: str
    content_id: str
    rating: float  # 0-5 scale
    timestamp: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            'user_id': self.user_id,
            'content_id': self.content_id,
            'rating': self.rating,
            'timestamp': self.timestamp.isoformat()
        }


@dataclass
class UserProfile:
    """Represents a user's profile and preferences."""
    user_id: str
    interests: List[str] = field(default_factory=list)  # keywords like 'sci-fi', 'romance'
    preferred_genres: List[str] = field(default_factory=list)
    ratings: Dict[str, Rating] = field(default_factory=dict)  # content_id -> Rating
    
    def add_rating(self, content_id: str, rating: float):
        """Add or update a rating."""
        self.ratings[content_id] = Rating(
            user_id=self.user_id,
            content_id=content_id,
            rating=rating
        )
    
    def get_average_rating(self) -> float:
        """Calculate average rating given by user."""
        if not self.ratings:
            return 2.5  # neutral default
        return sum(r.rating for r in self.ratings.values()) / len(self.ratings)
    
    def get_liked_content(self, threshold: float = 3.5) -> List[str]:
        """Get IDs of highly-rated content."""
        return [
            content_id for content_id, rating in self.ratings.items()
            if rating.rating >= threshold
        ]
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            'user_id': self.user_id,
            'interests': self.interests,
            'preferred_genres': self.preferred_genres,
            'ratings': {k: v.to_dict() for k, v in self.ratings.items()}
        }


class DataStore:
    """Simple in-memory storage for users and content."""
    
    def __init__(self):
        self.users: Dict[str, UserProfile] = {}
        self.content: Dict[str, Content] = {}
        self.content_by_title: Dict[str, str] = {}  # title -> content_id
    
    def add_user(self, user_id: str) -> UserProfile:
        """Add a new user or return existing."""
        if user_id not in self.users:
            self.users[user_id] = UserProfile(user_id=user_id)
        return self.users[user_id]
    
    def get_user(self, user_id: str) -> Optional[UserProfile]:
        """Get user profile."""
        return self.users.get(user_id)
    
    def add_content(self, content: Content):
        """Add content to the store."""
        self.content[content.id] = content
        self.content_by_title[content.title.lower()] = content.id
    
    def get_content(self, content_id: str) -> Optional[Content]:
        """Get content by ID."""
        return self.content.get(content_id)
    
    def get_content_by_title(self, title: str) -> Optional[Content]:
        """Get content by title."""
        content_id = self.content_by_title.get(title.lower())
        if content_id:
            return self.content[content_id]
        return None
    
    def get_all_content(self, content_type: Optional[str] = None) -> List[Content]:
        """Get all content, optionally filtered by type."""
        items = list(self.content.values())
        if content_type:
            items = [c for c in items if c.content_type == content_type]
        return items
    
    def save_to_file(self, filepath: str):
        """Save data to JSON file."""
        data = {
            'users': {k: v.to_dict() for k, v in self.users.items()},
            'content': {k: v.to_dict() for k, v in self.content.items()}
        }
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_from_file(self, filepath: str):
        """Load data from JSON file."""
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            # Load users
            for user_id, user_data in data.get('users', {}).items():
                user = UserProfile(
                    user_id=user_id,
                    interests=user_data.get('interests', []),
                    preferred_genres=user_data.get('preferred_genres', [])
                )
                for content_id, rating_data in user_data.get('ratings', {}).items():
                    user.add_rating(content_id, rating_data['rating'])
                self.users[user_id] = user
            
            # Load content
            for content_id, content_data in data.get('content', {}).items():
                content = Content(**content_data)
                self.add_content(content)
        except FileNotFoundError:
            pass  # Start with empty data
