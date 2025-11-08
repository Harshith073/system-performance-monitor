"""
System Performance Monitor - Flask Web Application
Real-time system monitoring dashboard with WebSocket support
"""

from flask import Flask, render_template, jsonify, request, send_file
from flask_socketio import SocketIO, emit
import json
import os
from datetime import datetime
from threading import Thread, Event
import time

from monitor import SystemMonitor
from logger import MetricsLogger

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'system-monitor-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# Load configuration
with open('config.json', 'r') as f:
    config = json.load(f)

# Initialize monitor and logger
monitor = SystemMonitor()
logger = MetricsLogger(
    log_file=config.get('log_file', 'logs/system_metrics.log'),
    max_entries=config.get('max_log_entries', 1000)
)

# Background thread control
thread = None
thread_stop_event = Event()


def background_thread():
    """Background thread to emit system metrics at regular intervals"""
    refresh_interval = config.get('refresh_interval', 2)

    while not thread_stop_event.is_set():
        metrics = monitor.get_all_metrics()

        # Log metrics if enabled
        if config.get('enable_logging', True):
            logger.log_metrics(metrics)

        # Emit to all connected clients
        socketio.emit('metrics_update', metrics, namespace='/monitor')

        time.sleep(refresh_interval)


@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html', config=config)


@app.route('/api/metrics')
def get_metrics():
    """API endpoint to get current system metrics"""
    return jsonify(monitor.get_all_metrics())


@app.route('/api/config', methods=['GET', 'POST'])
def handle_config():
    """Get or update configuration"""
    global config

    if request.method == 'POST':
        new_config = request.get_json()

        # Update config
        if 'refresh_interval' in new_config:
            config['refresh_interval'] = int(new_config['refresh_interval'])
        if 'enable_logging' in new_config:
            config['enable_logging'] = bool(new_config['enable_logging'])

        # Save to file
        with open('config.json', 'w') as f:
            json.dump(config, f, indent=2)

        return jsonify({'status': 'success', 'config': config})

    return jsonify(config)


@app.route('/api/history')
def get_history():
    """Get historical metrics data"""
    count = request.args.get('count', 50, type=int)
    return jsonify(logger.get_recent_metrics(count))


@app.route('/api/statistics')
def get_statistics():
    """Get statistics from logged data"""
    return jsonify(logger.get_statistics())


@app.route('/api/export/csv')
def export_csv():
    """Export metrics to CSV"""
    count = request.args.get('count', None, type=int)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'exports/metrics_{timestamp}.csv'

    result = logger.export_to_csv(filename, count)

    if os.path.exists(filename):
        return send_file(filename, as_attachment=True, download_name=f'metrics_{timestamp}.csv')
    else:
        return jsonify({'error': result}), 500


@app.route('/api/export/json')
def export_json():
    """Export metrics to JSON"""
    count = request.args.get('count', None, type=int)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'exports/metrics_{timestamp}.json'

    result = logger.export_to_json(filename, count)

    if os.path.exists(filename):
        return send_file(filename, as_attachment=True, download_name=f'metrics_{timestamp}.json')
    else:
        return jsonify({'error': result}), 500


@app.route('/api/clear_logs', methods=['POST'])
def clear_logs():
    """Clear logged metrics"""
    result = logger.clear_logs()
    return jsonify({'status': 'success', 'message': result})


@socketio.on('connect', namespace='/monitor')
def handle_connect():
    """Handle client connection"""
    global thread
    print('Client connected')

    # Start background thread if not already running
    if thread is None or not thread.is_alive():
        thread_stop_event.clear()
        thread = Thread(target=background_thread)
        thread.daemon = True
        thread.start()

    # Send initial data
    emit('metrics_update', monitor.get_all_metrics())


@socketio.on('disconnect', namespace='/monitor')
def handle_disconnect():
    """Handle client disconnection"""
    print('Client disconnected')


@socketio.on('request_metrics', namespace='/monitor')
def handle_metrics_request():
    """Handle manual metrics request"""
    emit('metrics_update', monitor.get_all_metrics())


if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('logs', exist_ok=True)
    os.makedirs('exports', exist_ok=True)

    # Run the app
    host = config.get('host', '0.0.0.0')
    port = config.get('port', 5000)

    print(f"Starting System Performance Monitor on http://{host}:{port}")
    socketio.run(app, host=host, port=port, debug=True, allow_unsafe_werkzeug=True)
