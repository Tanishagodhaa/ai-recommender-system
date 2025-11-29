"""
Interactive command-line interface for the recommendation system.
"""
from recommender import RecommenderSystem
from data_loader import load_sample_data
from models import DataStore


def print_separator():
    """Print a visual separator."""
    print("\n" + "=" * 70 + "\n")


def display_recommendations(recommendations, title="Recommendations"):
    """Display recommendations in a formatted way."""
    print(f"\n{title}:")
    print("-" * 70)
    
    if not recommendations:
        print("No recommendations found.")
        return
    
    for i, rec in enumerate(recommendations, 1):
        print(f"\n{i}. {rec['title']} ({rec.get('year', 'N/A')})")
        print(f"   Type: {rec['type'].title()}")
        print(f"   Genres: {', '.join(rec['genres'])}")
        
        if 'author_director' in rec and rec['author_director']:
            label = "Author" if rec['type'] == 'book' else "Director"
            print(f"   {label}: {rec['author_director']}")
        
        if 'score' in rec:
            print(f"   Match Score: {rec['score']}")
        
        if 'similarity' in rec:
            print(f"   Similarity: {rec['similarity']}")
        
        if 'mood_tags' in rec:
            print(f"   Mood: {', '.join(rec['mood_tags'])}")
        
        print(f"   Description: {rec['description']}")


def display_menu():
    """Display main menu options."""
    print("\n" + "=" * 70)
    print("AI-POWERED BOOK/MOVIE RECOMMENDER")
    print("=" * 70)
    print("\n1. Get Personalized Recommendations")
    print("2. Find Similar Content")
    print("3. Rate Content")
    print("4. Set/Update Interests")
    print("5. View User Profile")
    print("6. Browse All Content")
    print("7. Exit")
    print("\n" + "-" * 70)


def get_personalized_recommendations(recommender: RecommenderSystem, user_id: str):
    """Get personalized recommendations flow."""
    print("\n--- Get Personalized Recommendations ---")
    
    # Content type
    print("\nContent type:")
    print("1. Movies")
    print("2. Books")
    print("3. Both")
    type_choice = input("Choose option (1-3): ").strip()
    
    content_type = None
    if type_choice == "1":
        content_type = "movie"
    elif type_choice == "2":
        content_type = "book"
    
    # Mood
    print("\nCurrent mood (optional):")
    print("Examples: happy, sad, excited, relaxed, curious, romantic, motivated")
    mood = input("Enter mood (or press Enter to skip): ").strip()
    mood = mood if mood else None
    
    # Number of recommendations
    try:
        top_k = int(input("\nHow many recommendations? (default 5): ").strip() or "5")
    except ValueError:
        top_k = 5
    
    print("\nGenerating recommendations...")
    recommendations = recommender.get_recommendations(
        user_id=user_id,
        content_type=content_type,
        mood=mood,
        top_k=top_k
    )
    
    display_recommendations(recommendations, "Your Personalized Recommendations")


def find_similar_content(recommender: RecommenderSystem):
    """Find similar content flow."""
    print("\n--- Find Similar Content ---")
    
    title = input("\nEnter the title of a book or movie: ").strip()
    
    if not title:
        print("No title entered.")
        return
    
    try:
        top_k = int(input("How many similar items? (default 5): ").strip() or "5")
    except ValueError:
        top_k = 5
    
    print("\nFinding similar content...")
    similar = recommender.get_similar_content(title, top_k=top_k)
    
    if similar:
        display_recommendations(similar, f"Content Similar to '{title}'")
    else:
        print(f"\nCould not find '{title}' in the database.")


def rate_content(recommender: RecommenderSystem, user_id: str):
    """Rate content flow."""
    print("\n--- Rate Content ---")
    
    title = input("\nEnter the title of a book or movie: ").strip()
    
    if not title:
        print("No title entered.")
        return
    
    try:
        rating = float(input("Enter rating (0-5): ").strip())
        if 0 <= rating <= 5:
            recommender.add_rating(user_id, title, rating)
            print(f"\nRating saved! You rated '{title}' {rating}/5")
        else:
            print("Rating must be between 0 and 5.")
    except ValueError:
        print("Invalid rating. Please enter a number between 0 and 5.")


def set_interests(recommender: RecommenderSystem, user_id: str):
    """Set user interests flow."""
    print("\n--- Set/Update Interests ---")
    print("\nEnter your interests separated by commas.")
    print("Examples: science fiction, romance, adventure, mystery, thriller")
    
    interests_input = input("\nYour interests: ").strip()
    
    if interests_input:
        interests = [i.strip() for i in interests_input.split(",")]
        recommender.add_user_interests(user_id, interests)
        print(f"\nInterests updated: {', '.join(interests)}")
    else:
        print("No interests entered.")


def view_profile(recommender: RecommenderSystem, user_id: str):
    """View user profile flow."""
    print("\n--- User Profile ---")
    
    stats = recommender.get_user_stats(user_id)
    
    if not stats:
        print(f"\nNo profile found for user '{user_id}'")
        return
    
    print(f"\nUser ID: {stats['user_id']}")
    print(f"Total Ratings: {stats['total_ratings']}")
    print(f"Average Rating: {stats['average_rating']}/5")
    print(f"Liked Content: {stats['liked_content_count']} items")
    print(f"\nInterests: {', '.join(stats['interests']) if stats['interests'] else 'None set'}")
    print(f"Preferred Genres: {', '.join(stats['preferred_genres']) if stats['preferred_genres'] else 'None yet'}")


def browse_content(recommender: RecommenderSystem):
    """Browse all content flow."""
    print("\n--- Browse Content ---")
    print("\n1. View all movies")
    print("2. View all books")
    print("3. View all content")
    
    choice = input("\nChoose option (1-3): ").strip()
    
    content_type = None
    if choice == "1":
        content_type = "movie"
    elif choice == "2":
        content_type = "book"
    
    all_content = recommender.data_store.get_all_content(content_type)
    
    content_list = [
        {
            'title': c.title,
            'type': c.content_type,
            'genres': c.genres,
            'description': c.description,
            'author_director': c.author_director,
            'year': c.year,
            'mood_tags': c.mood_tags
        }
        for c in all_content
    ]
    
    display_recommendations(content_list, "Available Content")


def main():
    """Main application loop."""
    # Initialize system
    print("Initializing AI Recommender System...")
    data_store = DataStore()
    load_sample_data(data_store)
    recommender = RecommenderSystem(data_store)
    
    # Get user ID
    print_separator()
    user_id = input("Enter your user ID (or name): ").strip()
    if not user_id:
        user_id = "default_user"
    
    print(f"\nWelcome, {user_id}!")
    
    # Main loop
    while True:
        try:
            display_menu()
            choice = input("Choose an option (1-7): ").strip()
            
            if choice == "1":
                get_personalized_recommendations(recommender, user_id)
            elif choice == "2":
                find_similar_content(recommender)
            elif choice == "3":
                rate_content(recommender, user_id)
            elif choice == "4":
                set_interests(recommender, user_id)
            elif choice == "5":
                view_profile(recommender, user_id)
            elif choice == "6":
                browse_content(recommender)
            elif choice == "7":
                print("\nThank you for using the AI Recommender System!")
                print("Goodbye!")
                break
            else:
                print("\nInvalid option. Please choose 1-7.")
            
            input("\nPress Enter to continue...")
            
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
