# Flask MongoDB Atlas Application

A Flask web application that provides an API endpoint serving JSON data and a form submission system that stores data in MongoDB Atlas.

## Features

- **API Endpoint (`/api`)**: Returns JSON data from a backend file
- **Form Submission**: HTML form that submits data to MongoDB Atlas
- **Success Page**: Displays confirmation message after successful submission
- **Error Handling**: Displays errors on the form page without redirection

## Project Structure

```
flask-mongodb-app/
├── app.py                  # Main Flask application
├── data.json              # Backend data file for API endpoint
├── templates/
│   ├── index.html         # Form page
│   └── success.html       # Success confirmation page
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Prerequisites

- Python 3.8 or higher
- MongoDB Atlas account (free tier available)
- Git

## Setup Instructions

### 1. Clone or Navigate to the Project

```bash
cd C:\Users\Aryan\flask-mongodb-app
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows (PowerShell):**
```bash
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```bash
venv\Scripts\activate.bat
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MongoDB Atlas

#### Create MongoDB Atlas Cluster:

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Sign up or log in
3. Create a new cluster (free tier available)
4. Click "Connect" on your cluster
5. Choose "Connect your application"
6. Copy the connection string

#### Set Up Environment Variables:

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` file and replace with your MongoDB Atlas connection string:
   ```
   MONGODB_URI=mongodb+srv://your_username:your_password@cluster.mongodb.net/flask_app?retryWrites=true&w=majority
   ```

#### Configure Network Access:

1. In MongoDB Atlas, go to "Network Access"
2. Click "Add IP Address"
3. Either add your current IP or allow access from anywhere (0.0.0.0/0) for development

#### Create Database User:

1. In MongoDB Atlas, go to "Database Access"
2. Click "Add New Database User"
3. Create a user with username and password
4. Grant "Read and write to any database" permission

### 6. Run the Application

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000`

## Usage

### Access the Form
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

### View API Data
Navigate to:
```
http://127.0.0.1:5000/api
```

This endpoint returns JSON data from `data.json` file.

### Submit Form Data

1. Fill out the form with:
   - Name
   - Email
   - Message

2. Click "Submit Data"

3. If successful, you'll be redirected to the success page showing "Data submitted successfully"

4. If there's an error, it will be displayed on the form page

## Testing

### Test the API Endpoint

```bash
# Using curl
curl http://127.0.0.1:5000/api

# Or open in browser
# http://127.0.0.1:5000/api
```

Expected output:
```json
[
  {
    "id": 1,
    "name": "Product A",
    "price": 29.99,
    "category": "Electronics"
  },
  ...
]
```

### Test Form Submission

1. Open http://127.0.0.1:5000 in your browser
2. Fill out all fields
3. Submit the form
4. Verify redirection to success page
5. Check MongoDB Atlas to confirm data was inserted

## Verify Data in MongoDB Atlas

1. Log in to MongoDB Atlas
2. Click "Browse Collections"
3. Navigate to `flask_app` database → `submissions` collection
4. You should see your submitted data

## Screenshots Guide

For submission, capture screenshots of:

1. **Application Running**
   - Terminal showing Flask app running
   - Command: `python app.py`

2. **Form Page**
   - Browser showing the form at http://127.0.0.1:5000

3. **API Response**
   - Browser showing JSON data at http://127.0.0.1:5000/api

4. **Form Submission**
   - Filled form before submission

5. **Success Page**
   - Success page showing "Data submitted successfully"

6. **MongoDB Atlas Data**
   - MongoDB Atlas dashboard showing inserted data

7. **Error Handling** (Optional)
   - Form showing error message when MongoDB is not configured

## Troubleshooting

### MongoDB Connection Issues

**Error**: `MongoDB connection not configured`
- Ensure `.env` file exists with valid `MONGODB_URI`
- Check that your MongoDB Atlas cluster is running
- Verify network access settings in MongoDB Atlas

### Import Errors

**Error**: `ModuleNotFoundError: No module named 'flask'`
- Activate virtual environment
- Run `pip install -r requirements.txt`

### Port Already in Use

**Error**: `Address already in use`
- Change the port in `app.py`:
  ```python
  app.run(debug=True, port=5001)
  ```

## Project Files Explanation

### app.py
Main Flask application with three routes:
- `/` - Displays the form page
- `/api` - Returns JSON data from data.json
- `/submit` - Handles form submission to MongoDB
- `/success` - Displays success confirmation

### data.json
Backend data file containing sample product data returned by the `/api` endpoint.

### templates/index.html
HTML form page with styling. Displays error messages if submission fails.

### templates/success.html
Success confirmation page displayed after successful form submission.

## Technologies Used

- **Flask** - Python web framework
- **MongoDB Atlas** - Cloud database service
- **PyMongo** - MongoDB driver for Python
- **python-dotenv** - Environment variable management
- **HTML/CSS** - Frontend

## License

This project is for educational purposes.

## Author

Created as part of a Flask and MongoDB Atlas integration project.
