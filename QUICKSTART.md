# Quick Start Guide

## AI-Powered Book/Movie Recommender System

Your recommendation system has been successfully built and is ready to use!

## ✅ What's Working

- ✓ NLP-powered similarity search using TF-IDF
- ✓ Personalized recommendations based on interests, mood, and ratings
- ✓ 18 sample books and movies loaded
- ✓ Interactive CLI application
- ✓ Content similarity search
- ✓ User profile tracking

## 🚀 How to Use

### Option 1: Run the Example Demo
```bash
python example.py
```
This demonstrates all the system capabilities with a sample user.

### Option 2: Interactive Application
```bash
python main.py
```

Then you can:
1. **Get Personalized Recommendations** - Based on your interests, mood, and past ratings
2. **Find Similar Content** - Discover books/movies similar to ones you like
3. **Rate Content** - Help the system learn your preferences
4. **Set/Update Interests** - Tell the system what you like
5. **View User Profile** - See your stats and preferences
6. **Browse All Content** - Explore the full catalog

### Option 3: Use as a Library
```python
from recommender import RecommenderSystem
from data_loader import load_sample_data
from models import DataStore

# Initialize
data_store = DataStore()
load_sample_data(data_store)
recommender = RecommenderSystem(data_store)

# Set interests
recommender.add_user_interests("john", ["thriller", "mystery", "suspense"])

# Get recommendations with mood
recommendations = recommender.get_recommendations(
    user_id="john",
    mood="excited",
    content_type="movie",  # or "book" or None for both
    top_k=5
)

# Print results
for rec in recommendations:
    print(f"{rec['title']} - Score: {rec['score']}")

# Rate content to improve recommendations
recommender.add_rating("john", "The Dark Knight", 4.5)

# Find similar content
similar = recommender.get_similar_content("Inception", top_k=5)
```

## 📊 Sample Data Included

**Movies (8):**
- Inception
- Interstellar
- The Shawshank Redemption
- The Dark Knight
- Mad Max: Fury Road
- Her
- The Grand Budapest Hotel
- La La Land

**Books (10):**
- Dune
- The Martian
- Project Hail Mary
- 1984
- The Midnight Library
- The Seven Husbands of Evelyn Hugo
- Where the Crawdads Sing
- The Hobbit
- Atomic Habits
- The Silent Patient

## 🎯 How It Works

### Recommendation Algorithm

The system uses a **hybrid scoring approach** that combines:

1. **NLP Semantic Similarity (40%)** - TF-IDF vectors for content understanding
2. **Genre Matching (30%)** - Matches your preferred genres
3. **Mood Alignment (20%)** - Filters by your current emotional state
4. **Interest Keywords (10%)** - Matches your stated interests

### Mood Options

- `happy` - Uplifting, cheerful, lighthearted content
- `sad` - Emotional, touching, melancholic content
- `excited` - Thrilling, action-packed, intense content
- `relaxed` - Calm, peaceful, gentle content
- `curious` - Mysterious, intriguing, thought-provoking content
- `romantic` - Love stories, heartwarming, passionate content
- `motivated` - Inspiring, powerful, triumphant content

## 🔧 Technical Details

- **NLP Engine**: TF-IDF vectorization with scikit-learn
- **Similarity Metric**: Cosine similarity
- **Text Processing**: NLTK for tokenization and stopword removal
- **Storage**: In-memory data store (easily extensible to databases)

## 📝 Adding Your Own Content

Edit `data_loader.py` to add more books and movies:

```python
Content(
    id="unique_id",
    title="Your Movie Title",
    content_type="movie",  # or "book"
    genres=["Genre1", "Genre2"],
    description="Full description here",
    mood_tags=["tag1", "tag2"],
    year=2024,
    author_director="Director Name"
)
```

## 🎉 Next Steps

1. Try the example: `python example.py`
2. Run the interactive app: `python main.py`
3. Rate some content to see personalized recommendations improve
4. Experiment with different moods
5. Add your own favorite books and movies

Enjoy discovering new content! 🎬📚
