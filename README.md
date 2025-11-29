# AI-Powered Book/Movie Recommender

An intelligent recommendation engine that suggests books and movies based on:
- User interests
- Current mood
- Past ratings
- NLP-powered similarity search

## Features

- **Personalized Recommendations**: Tailored suggestions based on user preferences
- **Mood-Based Filtering**: Get recommendations matching your current mood
- **Semantic Search**: Advanced NLP for finding similar content
- **Rating System**: Learn from your feedback to improve recommendations
- **Modern Web Interface**: Beautiful Streamlit UI with interactive features

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Download NLTK data (runs automatically on first use)

## Usage

### 🌐 Web Interface (Recommended)

Launch the Streamlit web app:
```bash
streamlit run app.py
```

Then open your browser to: **http://localhost:8501**

**Features:**
- 🎯 Get personalized recommendations with filters
- 🔍 Find similar books/movies
- ⭐ Rate content interactively
- 📖 Browse the full catalog
- 👤 Track your profile and stats

### 💻 Command Line Interface

Run the interactive CLI:
```bash
python main.py
```

### 🧪 Example Demo

See the system in action:
```bash
python example.py
```

### 📚 Use as a Library

```python
from recommender import RecommenderSystem

# Initialize the system
recommender = RecommenderSystem()

# Add user interests
recommender.add_user_interests("user1", ["science fiction", "adventure", "space"])

# Get recommendations based on mood
recommendations = recommender.get_recommendations(
    user_id="user1",
    mood="excited",
    content_type="movie",
    top_k=5
)

# Rate content to improve future recommendations
recommender.add_rating("user1", "Inception", 4.5)
```

## Project Structure

- `models.py` - Data models for users, content, and ratings
- `nlp_engine.py` - NLP similarity search engine
- `recommender.py` - Main recommendation system
- `data_loader.py` - Sample data management
- `main.py` - Interactive CLI application
