from neo4j import GraphDatabase

URI = "bolt+s://db-08d75ad3.bravo.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "b20bce74ce443142e10bc73c69629d4b"
DATABASE = "sample-movies"


def explore_database():
    driver = GraphDatabase.driver(
        URI,
        auth=(USERNAME, PASSWORD)
    )

    try:
        with driver.session(database=DATABASE) as session:

            print("\n=== NODE LABELS ===")
            result = session.run("""
                MATCH (n)
                UNWIND labels(n) AS label
                RETURN DISTINCT label
                ORDER BY label
            """)

            for record in result:
                print("-", record["label"])

            print("\n=== RELATIONSHIP TYPES ===")
            result = session.run("""
                MATCH ()-[r]->()
                RETURN DISTINCT type(r) AS relationship
                ORDER BY relationship
            """)

            for record in result:
                print("-", record["relationship"])

            print("\n=== DATABASE COUNTS ===")
            result = session.run("""
                MATCH (n)
                OPTIONAL MATCH ()-[r]->()
                RETURN count(DISTINCT n) AS nodes,
                       count(DISTINCT r) AS relationships
            """)

            record = result.single()

            print("Nodes:", record["nodes"])
            print("Relationships:", record["relationships"])

            print("\n=== SAMPLE MOVIES ===")
            result = session.run("""
                MATCH (m:Movie)
                RETURN m
                LIMIT 10
            """)

            for record in result:
                print(record["m"])

    except Exception as e:
        print("\n❌ Error:")
        print(e)

    finally:
        driver.close()


if __name__ == "__main__":
    explore_database()