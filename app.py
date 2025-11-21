import os
import json
from flask import Flask, render_template, request, redirect, url_for, jsonify
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# MongoDB Atlas connection
MONGODB_URI = os.getenv('MONGODB_URI')
if MONGODB_URI:
    client = MongoClient(MONGODB_URI)
    db = client.get_database('flask_app')
    collection = db.submissions
else:
    client = None
    db = None
    collection = None

@app.route('/')
def index():
    """Render the main form page"""
    return render_template('index.html')

@app.route('/api')
def api():
    """API route that returns JSON data from backend file"""
    try:
        with open('data.json', 'r') as f:
            data = json.load(f)
        return jsonify(data)
    except FileNotFoundError:
        return jsonify({"error": "Data file not found"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON in data file"}), 500

@app.route('/submit', methods=['POST'])
def submit():
    """Handle form submission and insert data into MongoDB"""
    if not collection:
        error_message = "MongoDB connection not configured. Please set MONGODB_URI in .env file"
        return render_template('index.html', error=error_message)
    
    try:
        # Get form data
        form_data = {
            'name': request.form.get('name'),
            'email': request.form.get('email'),
            'message': request.form.get('message')
        }
        
        # Validate data
        if not all(form_data.values()):
            error_message = "All fields are required"
            return render_template('index.html', error=error_message)
        
        # Insert into MongoDB
        result = collection.insert_one(form_data)
        
        if result.inserted_id:
            return redirect(url_for('success'))
        else:
            error_message = "Failed to insert data into database"
            return render_template('index.html', error=error_message)
            
    except Exception as e:
        error_message = f"Error during submission: {str(e)}"
        return render_template('index.html', error=error_message)

@app.route('/success')
def success():
    """Display success page after successful form submission"""
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)
