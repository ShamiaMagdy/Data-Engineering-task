import json
from src.orchestrator import DataPipeline
from src.transformer import transform_data
from src.storage import save_to_db
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("YOUTUBE_API_KEY")

pipeline = DataPipeline(api_key)
pipeline.run_ingestion("data engineering") 
with open('data/raw/data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
    print(f"Number of raws: {len(data)}.")
    
print("Starting Data Transformation...")
transformed_data = transform_data()

print("Saving to Database...")
save_to_db(transformed_data)
print("Pipeline finished!")