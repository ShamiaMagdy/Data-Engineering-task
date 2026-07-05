import sqlite3

#I chose SQLite because it is a serverless, file-based database that facilitates rapid development and offers excellent portability for lightweight data pipelines.

#It effectively manages structured data using SQL, providing a simple yet powerful way to handle the datasets involved in this project without the overhead of maintaining a dedicated database server.

#I would transition to a more robust solution, such as PostgreSQL or a managed cloud service like BigQuery, if the project required handling millions of records or supporting concurrent multi-user access.

def save_to_db(data, db_name='db/youtube_data.db'):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS videos 
                      (video_id TEXT PRIMARY KEY, title TEXT, channel TEXT, 
                       publish_date TEXT, view_count INTEGER, like_count INTEGER, comment_count INTEGER)''')
    
    for row in data:
        values = (
            str(row['video_id']),
            str(row['title']),
            str(row['channel']),
            str(row['publish_date']),
            int(row['view_count']),
            int(row['like_count']),
            int(row['comment_count'])
        )
        
        cursor.execute('''INSERT OR REPLACE INTO videos VALUES (?,?,?,?,?,?,?)''', values)
        
    conn.commit()
    conn.close()