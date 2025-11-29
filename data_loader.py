"""
Sample data loader for books and movies.
"""
from models import Content, DataStore


def load_sample_data(data_store: DataStore):
    """Load sample books and movies into the data store."""
    
    # Sample Movies
    movies = [
        Content(
            id="m001",
            title="Inception",
            content_type="movie",
            genres=["Sci-Fi", "Thriller", "Action"],
            description="A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea into the mind of a CEO.",
            mood_tags=["complex", "mind-bending", "thrilling", "intense"],
            year=2010,
            author_director="Christopher Nolan"
        ),
        Content(
            id="m002",
            title="The Shawshank Redemption",
            content_type="movie",
            genres=["Drama"],
            description="Two imprisoned men bond over years, finding solace and eventual redemption through acts of common decency.",
            mood_tags=["inspiring", "emotional", "hopeful", "thoughtful"],
            year=1994,
            author_director="Frank Darabont"
        ),
        Content(
            id="m003",
            title="Interstellar",
            content_type="movie",
            genres=["Sci-Fi", "Drama", "Adventure"],
            description="A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
            mood_tags=["epic", "emotional", "thought-provoking", "adventurous"],
            year=2014,
            author_director="Christopher Nolan"
        ),
        Content(
            id="m004",
            title="The Grand Budapest Hotel",
            content_type="movie",
            genres=["Comedy", "Drama"],
            description="A writer encounters the owner of an aging high-class hotel, who tells him of his early years serving as a lobby boy.",
            mood_tags=["whimsical", "charming", "colorful", "lighthearted"],
            year=2014,
            author_director="Wes Anderson"
        ),
        Content(
            id="m005",
            title="Mad Max: Fury Road",
            content_type="movie",
            genres=["Action", "Adventure", "Sci-Fi"],
            description="In a post-apocalyptic wasteland, a woman rebels against a tyrannical ruler in search for her homeland.",
            mood_tags=["intense", "action-packed", "thrilling", "fast-paced"],
            year=2015,
            author_director="George Miller"
        ),
        Content(
            id="m006",
            title="Her",
            content_type="movie",
            genres=["Romance", "Sci-Fi", "Drama"],
            description="A lonely writer develops an unlikely relationship with an operating system designed to meet his every need.",
            mood_tags=["thoughtful", "intimate", "melancholic", "touching"],
            year=2013,
            author_director="Spike Jonze"
        ),
        Content(
            id="m007",
            title="The Dark Knight",
            content_type="movie",
            genres=["Action", "Crime", "Drama"],
            description="When the menace known as the Joker emerges, Batman must confront one of the greatest psychological tests.",
            mood_tags=["dark", "intense", "thrilling", "complex"],
            year=2008,
            author_director="Christopher Nolan"
        ),
        Content(
            id="m008",
            title="La La Land",
            content_type="movie",
            genres=["Musical", "Romance", "Drama"],
            description="A jazz musician and an aspiring actress fall in love while pursuing their dreams in Los Angeles.",
            mood_tags=["romantic", "dreamy", "uplifting", "bittersweet"],
            year=2016,
            author_director="Damien Chazelle"
        ),
    ]
    
    # Sample Books
    books = [
        Content(
            id="b001",
            title="Dune",
            content_type="book",
            genres=["Sci-Fi", "Adventure"],
            description="Paul Atreides travels to the dangerous desert planet Arrakis to take stewardship of the valuable resource known as 'spice'.",
            mood_tags=["epic", "complex", "political", "adventurous"],
            year=1965,
            author_director="Frank Herbert"
        ),
        Content(
            id="b002",
            title="The Midnight Library",
            content_type="book",
            genres=["Fiction", "Fantasy"],
            description="Between life and death there is a library that contains infinite books with stories of alternate lives. What would you do if you could undo your regrets?",
            mood_tags=["thoughtful", "hopeful", "philosophical", "uplifting"],
            year=2020,
            author_director="Matt Haig"
        ),
        Content(
            id="b003",
            title="Project Hail Mary",
            content_type="book",
            genres=["Sci-Fi", "Adventure"],
            description="A lone astronaut must save the earth from disaster in this science-based thriller from the author of The Martian.",
            mood_tags=["thrilling", "humorous", "intelligent", "exciting"],
            year=2021,
            author_director="Andy Weir"
        ),
        Content(
            id="b004",
            title="The Seven Husbands of Evelyn Hugo",
            content_type="book",
            genres=["Romance", "Drama", "Historical"],
            description="A reclusive Hollywood icon reveals her scandalous life story to an unknown journalist.",
            mood_tags=["emotional", "romantic", "dramatic", "captivating"],
            year=2017,
            author_director="Taylor Jenkins Reid"
        ),
        Content(
            id="b005",
            title="1984",
            content_type="book",
            genres=["Dystopian", "Sci-Fi", "Political"],
            description="In a totalitarian future society, a man rebels against the oppressive government surveillance.",
            mood_tags=["dark", "thought-provoking", "intense", "disturbing"],
            year=1949,
            author_director="George Orwell"
        ),
        Content(
            id="b006",
            title="The Martian",
            content_type="book",
            genres=["Sci-Fi", "Adventure"],
            description="An astronaut becomes stranded on Mars and must use his ingenuity to find a way to signal Earth that he is alive.",
            mood_tags=["humorous", "intelligent", "thrilling", "hopeful"],
            year=2011,
            author_director="Andy Weir"
        ),
        Content(
            id="b007",
            title="Where the Crawdads Sing",
            content_type="book",
            genres=["Mystery", "Romance", "Drama"],
            description="A woman who raised herself in the marshes becomes a suspect in the murder of a man she was once involved with.",
            mood_tags=["atmospheric", "emotional", "mysterious", "touching"],
            year=2018,
            author_director="Delia Owens"
        ),
        Content(
            id="b008",
            title="The Hobbit",
            content_type="book",
            genres=["Fantasy", "Adventure"],
            description="A reluctant hobbit joins a group of dwarves on a quest to reclaim their mountain home from a dragon.",
            mood_tags=["adventurous", "whimsical", "epic", "lighthearted"],
            year=1937,
            author_director="J.R.R. Tolkien"
        ),
        Content(
            id="b009",
            title="Atomic Habits",
            content_type="book",
            genres=["Self-Help", "Psychology"],
            description="An easy and proven way to build good habits and break bad ones with practical strategies.",
            mood_tags=["inspiring", "practical", "motivating", "transformative"],
            year=2018,
            author_director="James Clear"
        ),
        Content(
            id="b010",
            title="The Silent Patient",
            content_type="book",
            genres=["Thriller", "Mystery", "Psychological"],
            description="A woman shoots her husband and then never speaks again. A therapist becomes obsessed with uncovering her motive.",
            mood_tags=["suspenseful", "dark", "gripping", "twisted"],
            year=2019,
            author_director="Alex Michaelides"
        ),
    ]
    
    # Add all content to the data store
    for movie in movies:
        data_store.add_content(movie)
    
    for book in books:
        data_store.add_content(book)
    
    print(f"Loaded {len(movies)} movies and {len(books)} books into the system.")
