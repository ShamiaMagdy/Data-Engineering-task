import json

def transform_data(input_file='data/raw/data.json'):
    with open(input_file, 'r', encoding='utf-8') as f:
        raw_data = json.load(f)
    
    transformed_data = []
    for entry in raw_data:
        video = entry.get('video', {})
        details = entry.get('details', {}).get('items', [{}])[0]
        stats = details.get('statistics', {})
        
        record = {
            "video_id": video.get('id', {}).get('videoId') or video.get('id'),
            "title": video.get('snippet', {}).get('title'),
            "channel": video.get('snippet', {}).get('channelTitle'),
            "publish_date": video.get('snippet', {}).get('publishedAt'),
            "view_count": int(stats.get('viewCount', 0)),
            "like_count": int(stats.get('likeCount', 0)),
            "comment_count": int(stats.get('commentCount', 0))
        }
        transformed_data.append(record)
    return transformed_data