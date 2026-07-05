import json
import os
from src.api_client import YouTubeClient
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("YOUTUBE_API_KEY")

class DataPipeline:
    def __init__(self, api_key):
        self.client = YouTubeClient(api_key)

    def run_ingestion(self, query):
        videos = self.client.fetch_videos(query)
        raw_data = []
        
        for video in videos:
            try:
                v_id = video.get('id', {}).get('videoId')
                if not v_id:
                    v_id = video.get('id')
                
                details = self.client.fetch_video_details(v_id)
                comments = self.client.fetch_comments(v_id)
                
                raw_data.append({"video": video, "details": details, "comments": comments})
            
            except Exception as e:
                print(f"Failed to fetch details for video {v_id}: {e}")
                continue 
        
        os.makedirs('data/raw', exist_ok=True)
        
        with open('data/raw/data.json', 'w', encoding='utf-8') as f:
            json.dump(raw_data, f, ensure_ascii=False, indent=4)
        
        print("Data ingestion completed successfully!")