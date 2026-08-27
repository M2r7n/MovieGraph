\# MovieGraph



MovieGraph is a movie recommendation and exploration system built using \*\*Neo4j\*\*, \*\*Python\*\*, \*\*FastAPI\*\*, and a simple \*\*HTML/CSS/JavaScript frontend\*\*.



The project models movies, people, and genres as a graph and uses relationships between these entities to provide movie information and recommendations.



\## Project Overview



MovieGraph allows users to:



\- Browse all movies

\- Browse all people

\- Search for movies and people

\- View movie details

\- View actors and directors associated with a movie

\- View movie genres

\- Explore people and their movie credits

\- Receive movie recommendations based on graph relationships



The application uses Neo4j as the graph database and FastAPI as the backend API.



\## Technologies Used



\- \*\*Python 3\*\*

\- \*\*Neo4j\*\*

\- \*\*Neo4j Python Driver\*\*

\- \*\*FastAPI\*\*

\- \*\*Uvicorn\*\*

\- \*\*HTML\*\*

\- \*\*CSS\*\*

\- \*\*JavaScript\*\*

\- \*\*Git / GitHub\*\*



\## Project Structure



```text

MovieGraph/

│

├── backend/

│   ├── .env

│   ├── api.py

│   ├── database.py

│   ├── queries.py

│   └── add\_genres.py

│

├── frontend/

│   └── index.html

│

├── archive/

│

├── explore\_database.py

├── inspect\_graph.py

├── .gitignore

└── README.md

