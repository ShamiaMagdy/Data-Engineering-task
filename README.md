YouTube Data Pipeline
This project is an end-to-end data engineering pipeline that fetches video data from the YouTube Data API, transforms it into a structured format, and stores it in a local SQLite database for analysis.

Project Structure
src/orchestrator.py: Manages the API client and data flow.

src/transformer.py: Handles data cleaning and flattening.

src/storage.py: Manages SQLite database creation and data insertion.

db/: Contains the SQLite database file.

data/raw/: Stores raw JSON responses.

Setup Instructions
1. Prerequisites
Ensure you have Python 3.x installed. You will need a valid YouTube Data API Key.

2. Installation
Clone the repository and install the required dependencies:
git clone <https://github.com/ShamiaMagdy/Data-Engineering-task.git>
cd <Data-Engineering-task>
pip install -r requirements.txt

3. Configuration
Create a .env file in the root directory to securely store your API key:
YOUTUBE_API_KEY=your_api_key_here

