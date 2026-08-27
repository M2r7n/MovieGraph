from database import db, DATABASE


genre_data = {
    "The Matrix": ["Action", "Sci-Fi"],
    "The Matrix Reloaded": ["Action", "Sci-Fi"],
    "The Devil's Advocate": ["Drama", "Thriller"]
}


with db.driver.session(database=DATABASE) as session:

    for movie_title, genres in genre_data.items():

        for genre in genres:

            session.run("""
                MERGE (g:Genre {name: $genre})
                WITH g
                MATCH (m:Movie {title: $title})
                MERGE (m)-[:HAS_GENRE]->(g)
            """, genre=genre, title=movie_title)


print("Genres added successfully!")