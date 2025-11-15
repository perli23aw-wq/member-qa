
 Question-Answering API
This project is a simple question-answering service that can interpret natural-language questions about different members and provide answers by reading through their message history. It was created as part of an AI/ML Engineer assessment and demonstrates a practical approach to API design, lightweight NLP, and external API integration using Fast API.
What This Service Does
- Connects to a public API that provides member messages
- Identifies which member the question is about
- Looks for relevant information inside their past messages
- Extracts useful details like trips, reservations, preferences, dates, or updates
- Returns an answer in clean, human-readable text
- Includes fallback logic using mock data if the main API is unavailable
- Provides a single endpoint: POST /ask
How It Works 
1. A user sends a question like: “When is Layla planning her next trip?”
2. The API identifies the member’s name mentioned in the question.
3. It fetches all messages from the public API (with retry attempts).
4. It filters the messages that belong to that member.
5. It uses lightweight NLP and keyword patterns to understand what the question is asking.
6. It searches the messages for the most relevant answer and returns it.
How to Run the Project Locally
1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies
4. Start API with uvicorn
5. Open Swagger at- http://127.0.0.1:8000/docs
Example Questions
- When is Layla planning her trip to London?
- How many cars does Vikram Desai have?
- What are Amira’s favorite restaurants?
- Does Hans prefer aisle or window seating?
Design Notes 
1. Rule-Based NLP – simple, predictable, and the chosen solution.
2. Embedding-Based Search – more flexible but heavier.
3. LLM-Based Retrieval – powerful but depends on external models.
4. Fine-Tuned Model – requires training but more accurate for large datasets.
Insights & Anomalies in Dataset
- No messages mention car ownership.
- Several timestamps are in the future (synthetic data).
- Many members repeat similar types of requests.
- Few messages specify clear destinations.
- No explicit “favorite restaurants” exist in the data.
Deployment Notes
Easily deployable on Render, Railway, Fly.io, or Cloud Run.
Use uvicorn main:app --host 0.0.0.0 --port $PORT
Final Notes
This project is intentionally lightweight, focusing on clean API design, simple NLP, and extensibility for future ML enhancements.

<img width="468" height="649" alt="image" src="https://github.com/user-attachments/assets/ffd78f39-58ca-4b69-b69b-52d0cb215f36" />
