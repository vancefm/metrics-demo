import random
import time
import threading
from flask import Flask, jsonify, request
from prometheus_client import Counter, Histogram, Gauge, generate_latest, REGISTRY, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Custom metrics
http_requests_total = Counter(
    'http_requests_total',
    'Total number of HTTP requests',
    ['method', 'endpoint', 'status_code']
)

http_request_duration_seconds = Histogram(
    'http_request_duration_seconds',
    'Duration of HTTP requests in seconds',
    ['method', 'endpoint']
)

events_total = Counter(
    'events_total',
    'Total number of events processed',
    ['event_type']
)

event_processing_duration_ms = Gauge(
    'event_processing_duration_ms',
    'Duration of event processing in milliseconds',
    ['event_type']
)

# Middleware to track request metrics
@app.before_request
def before_request_handler():
    request.start_time = time.time()

@app.after_request
def after_request(response):
    if hasattr(request, 'start_time'):
        duration = time.time() - request.start_time
        http_request_duration_seconds.labels(
            method=request.method,
            endpoint=request.path
        ).observe(duration)
        http_requests_total.labels(
            method=request.method,
            endpoint=request.path,
            status_code=response.status_code
        ).inc()
    return response

# Routes
@app.route('/metrics')
def metrics():
    return generate_latest(REGISTRY), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/health')
def health():
    return jsonify({'status': 'ok'}), 200

@app.route('/event', methods=['POST'])
def event():
    event_type = request.args.get('type', 'unknown')
    processing_time = random.uniform(0, 1000)
    
    events_total.labels(event_type=event_type).inc()
    event_processing_duration_ms.labels(event_type=event_type).set(processing_time)
    
    return jsonify({
        'message': 'Event processed',
        'event_type': event_type,
        'processing_time': processing_time
    }), 200

# Background thread to simulate random events
def generate_events():
    event_types = ['user_login', 'user_logout', 'data_sync', 'error']
    while True:
        time.sleep(5)
        random_event = random.choice(event_types)
        processing_time = random.uniform(0, 500)
        
        events_total.labels(event_type=random_event).inc()
        event_processing_duration_ms.labels(event_type=random_event).set(processing_time)

if __name__ == '__main__':
    # Start event generator in background thread
    event_thread = threading.Thread(target=generate_events, daemon=True)
    event_thread.start()
    
    app.run(host='0.0.0.0', port=8080, debug=False)