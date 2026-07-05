Q1 — Why did you structure your solution the way you did?
I structured the solution into three distinct layers (Ingestion, Transformation, and Storage) to ensure Separation of Concerns, which makes the code maintainable and independently testable.

API Client/Orchestrator: Responsible for interacting with the API, fetching raw data, and saving it, ensuring data persistence even if subsequent operations fail.

Transformer: Responsible for cleaning and converting the data from its nested JSON structure into a flat, tabular format, making it analysis-ready.

Storage: Dedicated solely to database interactions, allowing for the flexibility to switch storage technologies (e.g., from SQLite to PostgreSQL) without affecting the ingestion or transformation logic.

Q2 — What would break at scale?
Sequential API Requests (Rate Limiting): My current approach performs requests sequentially, which is slow. I would address this by implementing asyncio or multithreading to increase throughput while respecting API rate limits.

Memory Constraints: Loading large datasets into a single JSON file consumes significant RAM. I would transition to Chunked/Batch Processing, where data is processed in smaller, manageable streams rather than loading the entire file into memory.

Database Writes: Inserting records one by one is inefficient at scale. I would switch to Bulk Inserts to significantly improve write performance and database throughput.

Q3 — What would you improve with more time?
I am not fully satisfied with the current implementation of Robust Error Handling. If a network connection drops during ingestion, the entire process must be restarted.
