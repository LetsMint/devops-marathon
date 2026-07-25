
import os
from flask import Flask
import redis

app = Flask(__name__)

# Connect to Redis if available
REDIS_HOST = os.environ.get("REDIS_HOST", "database")

@app.route("/")
def hello():
    try:
        cache = redis.Redis(host=REDIS_HOST, port=6379, socket_connect_timeout=1)
        visits = cache.incr("visits")
        visit_msg = f"Page visits count: {visits}"
    except (redis.exceptions.ConnectionError, redis.exceptions.TimeoutError):
        visit_msg = "Running in standalone mode (Redis database not connected)."

    return f"""
    <div style="text-align: center; margin-top: 50px; font-family: sans-serif;">
        <h1 style="color: #2b2b2b;">?? Hello from Docker on Render!</h1>
        <p style="font-size: 1.2rem; color: #666;">{visit_msg}</p>
    </div>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

