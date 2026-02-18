from flask import Flask, request, jsonify, send_from_directory
from cassandra.cluster import Cluster
import uuid
from datetime import datetime

app = Flask(__name__, static_url_path='')

# 1. Connect to Cassandra
# We use a try-except block so the app doesn't crash if Cassandra isn't ready
try:
    cluster = Cluster(['127.0.0.1']) 
    session = cluster.connect('feed_app')
    print("✅ Connected to Cassandra successfully!")
except Exception as e:
    print(f"❌ Could not connect to Cassandra: {e}")

# 2. Serve the Frontend
@app.route('/')
def home():
    return send_from_directory('static', 'index.html')

# 3. API: Get all posts
@app.route('/api/posts', methods=['GET'])
def get_posts():
    try:
        rows = session.execute('SELECT id, author, content, created_at FROM posts')
        posts = []
        for row in rows:
            posts.append({
                "id": str(row.id),
                "author": row.author,
                "content": row.content,
                "created_at": row.created_at
            })
        # Sort by newest first
        posts.sort(key=lambda x: x['created_at'], reverse=True)
        return jsonify(posts)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# 4. API: Create a new post
@app.route('/api/posts', methods=['POST'])
def add_post():
    data = request.json
    new_id = uuid.uuid4()
    current_time = datetime.now()
    
    query = "INSERT INTO posts (id, author, content, created_at) VALUES (%s, %s, %s, %s)"
    session.execute(query, (new_id, data['author'], data['content'], current_time))
    
    return jsonify({"message": "Post created successfully!"}), 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)