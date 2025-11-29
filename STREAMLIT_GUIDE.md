# 🌐 Streamlit Web Interface Guide

## 🚀 Launch the App

```bash
streamlit run app.py
```

**Access at:** http://localhost:8501

---

## 🎨 Interface Overview

### Sidebar - User Profile
- **Name/ID**: Set your user identity
- **Interests**: Enter comma-separated interests (e.g., "sci-fi, thriller, romance")
- **Stats**: View your ratings count, average rating, and preferences

### Main Tabs

#### 1. 🎯 Get Recommendations
**Find personalized content based on your profile**

- **Content Type**: Choose Movies, Books, or Both
- **Mood**: Select your current mood (Happy, Excited, Relaxed, etc.)
- **Count**: Number of recommendations (3-10)
- **Results**: Beautiful cards with:
  - Match score percentage
  - Full description
  - Genre and mood tags
  - Quick rating feature

#### 2. 🔍 Find Similar
**Discover content similar to what you love**

- Select any title from dropdown
- Choose how many similar items to show
- See similarity percentage for each match
- Compare side-by-side with original

#### 3. ⭐ Rate Content
**Help the AI learn your preferences**

- Browse all movies and books
- Filter by type (All/Movies/Books)
- Rate with slider (0-5 stars, 0.5 increments)
- See your existing ratings
- Instant save and update

#### 4. 📖 Browse All
**Explore the complete catalog**

- Filter by Type and Genre
- Interactive table view
- Detailed information panel
- View descriptions, creators, and tags

---

## 🎭 How Moods Work

The AI matches content to your emotional state:

- **Happy** → Uplifting, cheerful, lighthearted
- **Sad** → Emotional, touching, melancholic
- **Excited** → Thrilling, action-packed, intense
- **Relaxed** → Calm, peaceful, gentle
- **Curious** → Mysterious, intriguing, thought-provoking
- **Romantic** → Love stories, heartwarming, passionate
- **Motivated** → Inspiring, powerful, triumphant

---

## 💡 Tips for Best Results

1. **Set Your Interests First**
   - Add 3-5 keywords that describe what you like
   - Examples: "space exploration", "mystery", "comedy"

2. **Rate Some Content**
   - The more you rate, the better the recommendations
   - Rate at least 3-5 items to see meaningful patterns

3. **Use Mood Filtering**
   - Different moods will show different content
   - Great for finding the right watch for right now

4. **Explore Similar Content**
   - Found something you love? Find more like it!
   - Great for discovering new content in the same style

---

## 🎨 Visual Features

- **Gradient Cards**: Beautiful purple gradient design
- **Color-Coded Tags**:
  - 🟢 Green = Match Score
  - 🔴 Red = Mood Tags
  - 🔵 Blue = Genre Tags
- **Interactive Elements**: Sliders, dropdowns, and buttons
- **Responsive Layout**: Works on desktop and tablet
- **Real-time Updates**: Instant feedback on actions

---

## 🔧 Technical Details

- **Framework**: Streamlit
- **NLP Engine**: TF-IDF vectorization
- **Similarity**: Cosine similarity
- **State Management**: Session state for user data
- **Caching**: @st.cache_resource for performance

---

## 🎯 Sample Workflow

1. **Launch App**: `streamlit run app.py`
2. **Set Profile**: Enter your name and interests
3. **Browse Content**: Check out available movies/books
4. **Rate Items**: Rate 3-5 items you know about
5. **Get Recommendations**: Go to recommendations tab
6. **Select Mood**: Choose how you're feeling
7. **Discover**: Browse your personalized picks!
8. **Find More**: Use "Find Similar" for content you liked

---

## 🌟 Pro Tips

- **Save Often**: Click "Save Interests" after updating
- **Mix It Up**: Rate both movies and books for better variety
- **Try Different Moods**: Same user, different moods = different content
- **Use Quick Rate**: Rate directly from recommendations
- **Check Stats**: Monitor your profile to see preferences evolve

Enjoy discovering your next favorite content! 🎬📚
