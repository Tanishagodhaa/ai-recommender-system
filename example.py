"""
Example usage and testing of the recommendation system.
"""
from recommender import RecommenderSystem
from data_loader import load_sample_data
from models import DataStore


def example_usage():
    """Demonstrate the recommendation system capabilities."""
    
    print("=" * 70)
    print("AI-POWERED RECOMMENDER SYSTEM - EXAMPLE USAGE")
    print("=" * 70)
    
    # Initialize system
    print("\n1. Initializing system and loading data...")
    data_store = DataStore()
    load_sample_data(data_store)
    recommender = RecommenderSystem(data_store)
    
    # Create a user with interests
    print("\n2. Setting up user profile...")
    user_id = "alice"
    recommender.add_user_interests(
        user_id,
        ["science fiction", "space", "adventure", "mystery"]
    )
    print(f"   User '{user_id}' interests: science fiction, space, adventure, mystery")
    
    # Add some ratings
    print("\n3. Adding user ratings...")
    ratings = [
        ("Interstellar", 5.0),
        ("Inception", 4.5),
        ("The Martian", 4.8),
        ("Dune", 4.5)
    ]
    
    for title, rating in ratings:
        recommender.add_rating(user_id, title, rating)
        print(f"   Rated '{title}': {rating}/5")
    
    # Get personalized recommendations
    print("\n4. Getting personalized recommendations...")
    recommendations = recommender.get_recommendations(
        user_id=user_id,
        mood="excited",
        top_k=5
    )
    
    print("\n   TOP RECOMMENDATIONS:")
    print("   " + "-" * 66)
    for i, rec in enumerate(recommendations, 1):
        print(f"\n   {i}. {rec['title']} (Score: {rec['score']})")
        print(f"      Type: {rec['type'].title()} | Genres: {', '.join(rec['genres'])}")
        print(f"      {rec['description'][:80]}...")
    
    # Find similar content
    print("\n" + "=" * 70)
    print("\n5. Finding content similar to 'Inception'...")
    similar = recommender.get_similar_content("Inception", top_k=3)
    
    print("\n   SIMILAR CONTENT:")
    print("   " + "-" * 66)
    for i, item in enumerate(similar, 1):
        print(f"\n   {i}. {item['title']} (Similarity: {item['similarity']})")
        print(f"      {item['description'][:80]}...")
    
    # User stats
    print("\n" + "=" * 70)
    print("\n6. User profile statistics...")
    stats = recommender.get_user_stats(user_id)
    print(f"\n   User: {stats['user_id']}")
    print(f"   Total Ratings: {stats['total_ratings']}")
    print(f"   Average Rating: {stats['average_rating']}/5")
    print(f"   Interests: {', '.join(stats['interests'])}")
    print(f"   Preferred Genres: {', '.join(stats['preferred_genres'])}")
    
    # Different mood recommendations
    print("\n" + "=" * 70)
    print("\n7. Getting recommendations for different moods...")
    
    moods = ["relaxed", "romantic"]
    for mood in moods:
        print(f"\n   MOOD: {mood.upper()}")
        print("   " + "-" * 66)
        mood_recs = recommender.get_recommendations(
            user_id=user_id,
            mood=mood,
            top_k=3
        )
        for i, rec in enumerate(mood_recs, 1):
            print(f"   {i}. {rec['title']} (Score: {rec['score']})")
    
    # Content type filtering
    print("\n" + "=" * 70)
    print("\n8. Getting book-only recommendations...")
    book_recs = recommender.get_recommendations(
        user_id=user_id,
        content_type="book",
        top_k=3
    )
    
    print("\n   TOP BOOK RECOMMENDATIONS:")
    print("   " + "-" * 66)
    for i, rec in enumerate(book_recs, 1):
        print(f"   {i}. {rec['title']} by {rec['author_director']}")
        print(f"      Score: {rec['score']} | Genres: {', '.join(rec['genres'])}")
    
    print("\n" + "=" * 70)
    print("\nExample completed successfully!")
    print("=" * 70)


if __name__ == "__main__":
    example_usage()
