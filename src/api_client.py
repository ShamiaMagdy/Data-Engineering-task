import requests
import os

class YouTubeClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://www.googleapis.com/youtube/v3"

    def fetch_videos(self, query, max_results=50):
        url = f"{self.base_url}/search?part=snippet&type=video&q={query}&maxResults={max_results}&key={self.api_key}"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json().get('items', [])
        else:
            print(f"Error fetching videos: {response.status_code}")
            return []

    def fetch_video_details(self, video_id):
        url = f"{self.base_url}/videos?part=statistics&id={video_id}&key={self.api_key}"
        return requests.get(url).json()

    def fetch_comments(self, video_id):
        url = f"{self.base_url}/commentThreads?part=snippet&videoId={video_id}&key={self.api_key}"
        return requests.get(url).json()