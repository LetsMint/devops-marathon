from flask import Flask
import redis

app = Flask(__name__)
r = redis.Redis(host='database', port=6379, db=0)

@app.route('/')
def hello():
    views = r.incr('page_views')
    return f'<h1>Welcome! Page Views: {views}</h1>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
