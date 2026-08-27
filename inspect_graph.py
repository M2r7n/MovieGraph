from neo4j import GraphDatabase

URI = "bolt+s://db-08d75ad3.bravo.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "b20bce74ce443142e10bc73c69629d4b"
DATABASE = "sample-movies"


def inspect_graph():
    driver = GraphDatabase.driver(
        URI,
        auth=(USERNAME, PASSWORD)
    )

    try:
        with driver.session(database=DATABASE) as session:

            print("\n=== ALL PEOPLE ===")

            result = session.run("""
                MATCH (p:Person)
                RETURN p.name AS name
                ORDER BY name
            """)

            for record in result:
                print("-", record["name"])

            print("\n=== ALL MOVIES ===")

            result = session.run("""
                MATCH (m:Movie)
                RETURN m.title AS title, m.released AS released
                ORDER BY released
            """)

            for record in result:
                print(
                    f"- {record['title']} ({record['released']})"
                )

            print("\n=== ALL RELATIONSHIPS ===")

            result = session.run("""
                MATCH (p:Person)-[r]->(m:Movie)
                RETURN p.name AS person,
                       type(r) AS relationship,
                       m.title AS movie
                ORDER BY person, relationship, movie
            """)

            for record in result:
                print(
                    f"- {record['person']} "
                    f"--[{record['relationship']}]--> "
                    f"{record['movie']}"
                )

    except Exception as e:
        print("\n❌ Error:")
        print(e)

    finally:
        driver.close()


if __name__ == "__main__":
    inspect_graph()