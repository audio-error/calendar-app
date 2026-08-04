from flask import Flask, jsonify, request, send_from_directory
import json
import os
from pathlib import Path

app = Flask(__name__)

#Claude Haiku 4.5 4/8/2026
#This app hosts a calendar html page. The user selects days to cross them off which are stored as json entries
#The user may also select a date to count down to. This is also stored in the json data

# File to store calendar data
DATA_FILE = 'calendar_data.json'

def load_calendar_data():
    """Load calendar data from JSON file"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}

def save_calendar_data(data):
    """Save calendar data to JSON file"""
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)
        return True
    except IOError as e:
        print(f"Error saving calendar data: {e}")
        return False

@app.route('/')
def index():
    """Serve the main calendar page"""
    return send_from_directory('.', 'index.html')

@app.route('/api/calendar', methods=['GET'])
def get_calendar():
    """Get all completed days"""
    data = load_calendar_data()
    return jsonify(data)

@app.route('/api/calendar', methods=['POST'])
def save_calendar():
    """Save completed days"""
    try:
        data = request.get_json()
        if save_calendar_data(data):
            return jsonify({'status': 'success'}), 200
        else:
            return jsonify({'status': 'error', 'message': 'Failed to save'}), 500
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

if __name__ == '__main__':
    # For development with Waitress
    from waitress import serve
    print("Starting server at http://localhost:8080")
    serve(app, host='0.0.0.0', port=8080)
