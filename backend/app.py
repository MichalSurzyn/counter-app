from flask import Flask, jsonify
from flask_cors import CORS
import redis
import os

app = Flask(__name__)
CORS(app)

# Połączenie z Redis
redis_host = os.environ.get('REDIS_HOST', 'redis')
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)

@app.route('/counter', methods=['GET'])
def get_counter():
    count = r.get('counter')
    if count is None:
        r.set('counter', 0)
        count = 0
    return jsonify({'count': int(count)})

@app.route('/increment', methods=['POST'])
def increment():
    r.incr('counter')
    count = r.get('counter')
    return jsonify({'count': int(count)})

@app.route('/reset', methods=['POST'])
def reset():
    r.set('counter', 0)
    return jsonify({'count': 0})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)