"""
Streamlit web interface for the AI-powered recommender system.
"""
import streamlit as st
import pandas as pd
from recommender import RecommenderSystem
from data_loader import load_sample_data
from models import DataStore
import time

# Page configuration
st.set_page_config(
    page_title="AI Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 1rem 0;
    }
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .content-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .score-badge {
        background: #4CAF50;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
        margin: 0.5rem 0;
    }
    .mood-tag {
        background: #FF6B6B;
        color: white;
        padding: 0.2rem 0.6rem;
        border-radius: 15px;
        font-size: 0.85rem;
        margin: 0.2rem;
        display: inline-block;
    }
    .genre-tag {
        background: #4ECDC4;
        color: white;
        padding: 0.2rem 0.6rem;
        border-radius: 15px;
        font-size: 0.85rem;
        margin: 0.2rem;
        display: inline-block;
    }
    .stButton>button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 2rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
@st.cache_resource
def initialize_system():
    """Initialize the recommender system (cached)."""
    data_store = DataStore()
    load_sample_data(data_store)
    recommender = RecommenderSystem(data_store)
    return recommender

def initialize_session_state():
    """Initialize session state variables."""
    if 'user_id' not in st.session_state:
        st.session_state.user_id = "guest_user"
    if 'initialized' not in st.session_state:
        st.session_state.initialized = False

# Initialize
initialize_session_state()
recommender = initialize_system()

# Header
st.markdown('<div class="main-header">🎬 AI-Powered Recommender 📚</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Discover your next favorite book or movie with AI</div>', unsafe_allow_html=True)

# Sidebar - User Profile
with st.sidebar:
    st.header("👤 User Profile")
    
    # User ID
    user_id = st.text_input("Your Name/ID", value=st.session_state.user_id, key="user_input")
    if user_id != st.session_state.user_id:
        st.session_state.user_id = user_id
    
    st.divider()
    
    # User interests
    st.subheader("🎯 Your Interests")
    interests_input = st.text_area(
        "Enter your interests (comma-separated)",
        placeholder="e.g., science fiction, romance, thriller, adventure",
        help="These help us understand what you like"
    )
    
    if st.button("💾 Save Interests", width="stretch"):
        if interests_input:
            interests = [i.strip() for i in interests_input.split(",")]
            recommender.add_user_interests(st.session_state.user_id, interests)
            st.success(f"✅ Saved {len(interests)} interests!")
        else:
            st.warning("⚠️ Please enter some interests")
    
    st.divider()
    
    # User stats
    st.subheader("📊 Your Stats")
    stats = recommender.get_user_stats(st.session_state.user_id)
    
    if stats:
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Ratings", stats['total_ratings'])
        with col2:
            st.metric("Avg Rating", f"{stats['average_rating']:.1f}/5")
        
        if stats['interests']:
            st.caption("**Interests:**")
            st.write(", ".join(stats['interests'][:5]))
        
        if stats['preferred_genres']:
            st.caption("**Favorite Genres:**")
            st.write(", ".join(stats['preferred_genres'][:5]))
    else:
        st.info("Start rating content to see your stats!")

# Main content area - Tabs
tab1, tab2, tab3, tab4 = st.tabs(["🎯 Get Recommendations", "🔍 Find Similar", "⭐ Rate Content", "📖 Browse All"])

# TAB 1: Get Recommendations
with tab1:
    st.header("Get Personalized Recommendations")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        content_type_option = st.selectbox(
            "Content Type",
            ["Both", "Movies", "Books"],
            help="Filter by content type"
        )
        content_type = None
        if content_type_option == "Movies":
            content_type = "movie"
        elif content_type_option == "Books":
            content_type = "book"
    
    with col2:
        mood = st.selectbox(
            "Your Current Mood",
            ["None", "Happy", "Sad", "Excited", "Relaxed", "Curious", "Romantic", "Motivated"],
            help="Match content to your mood"
        )
        mood = None if mood == "None" else mood.lower()
    
    with col3:
        top_k = st.slider("Number of Recommendations", 3, 10, 5)
    
    if st.button("🎯 Get Recommendations", width="stretch", type="primary"):
        with st.spinner("🤖 AI is analyzing your preferences..."):
            recommendations = recommender.get_recommendations(
                user_id=st.session_state.user_id,
                content_type=content_type,
                mood=mood,
                top_k=top_k
            )
        
        if recommendations:
            st.success(f"✨ Found {len(recommendations)} recommendations for you!")
            
            for i, rec in enumerate(recommendations, 1):
                with st.container():
                    col_a, col_b = st.columns([3, 1])
                    
                    with col_a:
                        # Title and type
                        icon = "🎬" if rec['type'] == 'movie' else "📚"
                        st.markdown(f"### {i}. {icon} {rec['title']}")
                        
                        # Year and author/director
                        if rec.get('year') and rec.get('author_director'):
                            label = "Director" if rec['type'] == 'movie' else "Author"
                            st.caption(f"**{rec['year']}** | {label}: {rec['author_director']}")
                        
                        # Description
                        st.write(rec['description'])
                        
                        # Genres
                        st.markdown(
                            " ".join([f'<span class="genre-tag">{g}</span>' for g in rec['genres']]),
                            unsafe_allow_html=True
                        )
                        
                        # Moods
                        if rec.get('mood_tags'):
                            st.markdown(
                                " ".join([f'<span class="mood-tag">{m}</span>' for m in rec['mood_tags']]),
                                unsafe_allow_html=True
                            )
                    
                    with col_b:
                        # Score
                        st.markdown(
                            f'<div class="score-badge">Match: {rec["score"]:.2%}</div>',
                            unsafe_allow_html=True
                        )
                        
                        # Quick rate button
                        rating = st.select_slider(
                            "Quick Rate",
                            options=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0],
                            value=3.0,
                            key=f"rate_rec_{i}"
                        )
                        if st.button("Rate", key=f"btn_rate_rec_{i}"):
                            recommender.add_rating(st.session_state.user_id, rec['title'], rating)
                            st.success(f"✅ Rated!")
                    
                    st.divider()
        else:
            st.warning("⚠️ No recommendations found. Try adjusting your filters or adding interests!")

# TAB 2: Find Similar
with tab2:
    st.header("Find Similar Content")
    st.write("Enter the title of a book or movie to find similar content")
    
    # Get all titles for autocomplete
    all_content = recommender.data_store.get_all_content()
    all_titles = [c.title for c in all_content]
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        selected_title = st.selectbox(
            "Select or type a title",
            options=all_titles,
            help="Choose from available content"
        )
    
    with col2:
        similar_count = st.number_input("How many?", min_value=1, max_value=10, value=5)
    
    if st.button("🔍 Find Similar", width="stretch", type="primary"):
        with st.spinner("🔎 Searching for similar content..."):
            similar = recommender.get_similar_content(selected_title, top_k=similar_count)
        
        if similar:
            st.success(f"✨ Found {len(similar)} similar items!")
            
            # Show original
            original = recommender.data_store.get_content_by_title(selected_title)
            if original:
                st.subheader(f"Original: {selected_title}")
                icon = "🎬" if original.content_type == 'movie' else "📚"
                st.caption(f"{icon} {' | '.join(original.genres)}")
                st.write(original.description)
                st.divider()
            
            st.subheader("Similar Content:")
            
            for i, item in enumerate(similar, 1):
                col_a, col_b = st.columns([4, 1])
                
                with col_a:
                    icon = "🎬" if item['type'] == 'movie' else "📚"
                    st.markdown(f"**{i}. {icon} {item['title']}**")
                    st.write(item['description'])
                    st.markdown(
                        " ".join([f'<span class="genre-tag">{g}</span>' for g in item['genres']]),
                        unsafe_allow_html=True
                    )
                
                with col_b:
                    similarity_pct = item['similarity'] * 100
                    st.metric("Similarity", f"{similarity_pct:.1f}%")
                
                st.divider()
        else:
            st.error("❌ Could not find similar content")

# TAB 3: Rate Content
with tab3:
    st.header("Rate Content")
    st.write("Rate books and movies to improve your recommendations")
    
    # Display content by type
    content_type_filter = st.radio(
        "Show:",
        ["All", "Movies", "Books"],
        horizontal=True
    )
    
    filter_map = {"All": None, "Movies": "movie", "Books": "book"}
    filtered_content = recommender.data_store.get_all_content(filter_map[content_type_filter])
    
    # Get user's existing ratings
    user = recommender.data_store.get_user(st.session_state.user_id)
    user_ratings = user.ratings if user else {}
    
    # Display content in grid
    cols = st.columns(2)
    
    for idx, content in enumerate(filtered_content):
        with cols[idx % 2]:
            with st.expander(f"{'🎬' if content.content_type == 'movie' else '📚'} {content.title}"):
                st.write(content.description)
                st.caption(f"**Genres:** {', '.join(content.genres)}")
                
                # Current rating if exists
                current_rating = None
                if content.id in user_ratings:
                    current_rating = user_ratings[content.id].rating
                    st.info(f"⭐ Your current rating: {current_rating}/5")
                
                # Rating slider
                rating = st.slider(
                    "Your Rating",
                    min_value=0.0,
                    max_value=5.0,
                    value=current_rating if current_rating else 3.0,
                    step=0.5,
                    key=f"rating_{content.id}"
                )
                
                if st.button("💾 Save Rating", key=f"save_{content.id}"):
                    recommender.add_rating(st.session_state.user_id, content.title, rating)
                    st.success(f"✅ Rated '{content.title}' as {rating}/5")
                    time.sleep(0.5)
                    st.rerun()

# TAB 4: Browse All
with tab4:
    st.header("Browse All Content")
    
    # Filters
    col1, col2 = st.columns(2)
    
    with col1:
        browse_type = st.selectbox("Type", ["All", "Movies", "Books"])
    
    with col2:
        all_genres = set()
        for c in recommender.data_store.get_all_content():
            all_genres.update(c.genres)
        selected_genre = st.selectbox("Genre", ["All"] + sorted(list(all_genres)))
    
    # Get filtered content
    type_filter = None
    if browse_type == "Movies":
        type_filter = "movie"
    elif browse_type == "Books":
        type_filter = "book"
    
    all_items = recommender.data_store.get_all_content(type_filter)
    
    # Apply genre filter
    if selected_genre != "All":
        all_items = [c for c in all_items if selected_genre in c.genres]
    
    st.write(f"**Found {len(all_items)} items**")
    
    # Create DataFrame for display
    df_data = []
    for content in all_items:
        df_data.append({
            "Title": content.title,
            "Type": "🎬 Movie" if content.content_type == "movie" else "📚 Book",
            "Genres": ", ".join(content.genres),
            "Year": content.year or "N/A",
            "Creator": content.author_director or "N/A",
            "Moods": ", ".join(content.mood_tags)
        })
    
    if df_data:
        df = pd.DataFrame(df_data)
        
        # Display as interactive table
        st.dataframe(
            df,
            width="stretch",
            hide_index=True,
            column_config={
                "Title": st.column_config.TextColumn("Title", width="medium"),
                "Type": st.column_config.TextColumn("Type", width="small"),
                "Genres": st.column_config.TextColumn("Genres", width="medium"),
            }
        )
        
        # Details section
        st.divider()
        st.subheader("View Details")
        
        selected_item = st.selectbox("Select an item for details:", [item['Title'] for item in df_data])
        
        if selected_item:
            content = recommender.data_store.get_content_by_title(selected_item)
            if content:
                col_a, col_b = st.columns([2, 1])
                
                with col_a:
                    icon = "🎬" if content.content_type == 'movie' else "📚"
                    st.markdown(f"### {icon} {content.title}")
                    if content.author_director and content.year:
                        label = "Director" if content.content_type == 'movie' else "Author"
                        st.caption(f"**{label}:** {content.author_director} | **Year:** {content.year}")
                    st.write(content.description)
                
                with col_b:
                    st.markdown("**Genres:**")
                    st.markdown(
                        " ".join([f'<span class="genre-tag">{g}</span>' for g in content.genres]),
                        unsafe_allow_html=True
                    )
                    st.markdown("**Moods:**")
                    st.markdown(
                        " ".join([f'<span class="mood-tag">{m}</span>' for m in content.mood_tags]),
                        unsafe_allow_html=True
                    )

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>🤖 Powered by AI | Built with Streamlit</p>
    <p style='font-size: 0.9rem;'>Using TF-IDF NLP for semantic similarity matching</p>
</div>
""", unsafe_allow_html=True)
