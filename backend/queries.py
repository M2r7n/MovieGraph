from database import db, DATABASE


def find_movie(title):
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (m:Movie {title: $title})
            OPTIONAL MATCH (actor:Person)-[:ACTED_IN]->(m)
            OPTIONAL MATCH (director:Person)-[:DIRECTED]->(m)

            RETURN m.title AS title,
                   m.released AS released,
                   collect(DISTINCT actor.name) AS actors,
                   collect(DISTINCT director.name) AS directors
        """, title=title)

        record = result.single()

        if record is None or record["title"] is None:
            return None

        return {
            "title": record["title"],
            "released": record["released"],
            "actors": record["actors"],
            "directors": record["directors"]
        }


def find_person(name):
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (p:Person {name: $name})
            OPTIONAL MATCH (p)-[:ACTED_IN]->(actedMovie:Movie)
            OPTIONAL MATCH (p)-[:DIRECTED]->(directedMovie:Movie)

            RETURN p.name AS name,
                   collect(DISTINCT {
                       title: actedMovie.title,
                       released: actedMovie.released
                   }) AS acted_in,
                   collect(DISTINCT {
                       title: directedMovie.title,
                       released: directedMovie.released
                   }) AS directed
        """, name=name)

        record = result.single()

        if record is None or record["name"] is None:
            return None

        return {
            "name": record["name"],
            "acted_in": record["acted_in"],
            "directed": record["directed"]
        }


def get_all_movies():
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (m:Movie)
            RETURN m.title AS title,
                   m.released AS released
            ORDER BY m.released
        """)

        return [
            {
                "title": record["title"],
                "released": record["released"]
            }
            for record in result
        ]


def get_all_people():
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (p:Person)
            RETURN p.name AS name
            ORDER BY p.name
        """)

        return [
            {
                "name": record["name"]
            }
            for record in result
        ]


def get_movie_actors(title):
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (m:Movie {title: $title})
            OPTIONAL MATCH (p:Person)-[:ACTED_IN]->(m)

            RETURN m.title AS title,
                   collect(DISTINCT p.name) AS actors
        """, title=title)

        record = result.single()

        if record is None or record["title"] is None:
            return None

        return {
            "title": record["title"],
            "actors": [
                actor for actor in record["actors"]
                if actor is not None
            ]
        }
def get_movie_directors(title):
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (m:Movie {title: $title})
            OPTIONAL MATCH (p:Person)-[:DIRECTED]->(m)

            RETURN m.title AS title,
                   collect(DISTINCT p.name) AS directors
        """, title=title)

        record = result.single()

        if record is None or record["title"] is None:
            return None

        return {
            "title": record["title"],
            "directors": [
                director for director in record["directors"]
                if director is not None
            ]
        }


def get_movie_genres(title):
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (m:Movie {title: $title})
            OPTIONAL MATCH (m)-[:HAS_GENRE]->(g:Genre)

            RETURN m.title AS title,
                   collect(DISTINCT g.name) AS genres
        """, title=title)

        record = result.single()

        if record is None or record["title"] is None:
            return None

        return {
            "title": record["title"],
            "genres": [
                genre for genre in record["genres"]
                if genre is not None
            ]
        }
def get_movie_relationships(title):
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (m:Movie {title: $title})-[r]-(x)
            RETURN type(r) AS relationship,
                   labels(x) AS labels,
                   x.name AS name,
                   x.title AS movie_title
        """, title=title)

        return [
            {
                "relationship": record["relationship"],
                "labels": record["labels"],
                "name": record["name"],
                "movie_title": record["movie_title"]
            }
            for record in result
        ]
def get_recommendations(title):
    with db.driver.session(database=DATABASE) as session:
        result = session.run("""
            MATCH (m:Movie {title: $title})

            MATCH (recommended:Movie)

            WHERE recommended.title <> $title

            OPTIONAL MATCH (m)-[:HAS_GENRE]->(g:Genre)<-[:HAS_GENRE]-(recommended)

            OPTIONAL MATCH (actor:Person)-[:ACTED_IN]->(m)
            OPTIONAL MATCH (actor)-[:ACTED_IN]->(recommended)

            OPTIONAL MATCH (director:Person)-[:DIRECTED]->(m)
            OPTIONAL MATCH (director)-[:DIRECTED]->(recommended)

            WITH recommended,
     count(DISTINCT g) AS shared_genres,
     count(DISTINCT actor) AS shared_actors,
     count(DISTINCT director) AS shared_directors

            WITH recommended,
                 shared_genres,
                 shared_actors,
                 shared_directors,
                 (
                     shared_genres * 2 +
                     shared_actors +
                     shared_directors * 3
                 ) AS score
         WHERE score > 0
              AND recommended.title <> $title
            RETURN recommended.title AS title,
                   recommended.released AS released,
                   shared_genres,
                   shared_actors,
                   shared_directors,
                   score

            ORDER BY score DESC, released DESC
            LIMIT 5
        """, title=title)

        return [
            {
                "title": record["title"],
                "released": record["released"],
                "shared_genres": record["shared_genres"],
                "shared_actors": record["shared_actors"],
                "shared_directors": record["shared_directors"],
                "score": record["score"]
            }
            for record in result
        ]