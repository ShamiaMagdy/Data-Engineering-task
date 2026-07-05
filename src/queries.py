import sqlite3

def run_analytics():
    conn = sqlite3.connect('db/youtube_data.db')
    cursor = conn.cursor()
    
    print("--- 1. Top 5 Videos by Views ---")
    cursor.execute("SELECT title, view_count, channel FROM videos ORDER BY view_count DESC LIMIT 5")
    rows = cursor.fetchall()
    for row in rows:
        print(f"Title: {row[0]} | Views: {row[1]} | Channel: {row[2]}")
        
    print("\n--- 2. Average Views per Channel ---")
    cursor.execute("SELECT channel, AVG(view_count) as avg_views FROM videos GROUP BY channel ORDER BY avg_views DESC")
    for row in cursor.fetchall():
        print(f"Channel: {row[0]} | Avg Views: {row[1]:.2f}")
        
    print("\n--- 3. Videos published in the last 30 days ---")
    cursor.execute("SELECT COUNT(*) FROM videos WHERE publish_date >= date('now', '-30 days')")
    count = cursor.fetchone()[0]
    print(f"Total videos published in last 30 days: {count}")    
    
    conn.close()

run_analytics()