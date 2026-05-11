# Job Tracker

A full-stack web app to track job applications, built with Django, MySQL, and vanilla JavaScript.

## Features
- Add, edit, and delete job applications
- Track application status: Saved, Applied, Interview, Offer, Rejected
- Live search and filter by company, role, or status
- Clean responsive UI

## Tech Stack
- **Backend:** Python, Django
- **Database:** MySQL
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **Other:** Git, python-dotenv

## Setup Instructions

### 1. Clone the repo
git clone <your-repo-url>
cd job-tracker

### 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Set up environment variables
Create a `.env` file in the project root:
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=job_tracker

### 5. Set up the database
mysql -u root -p < schema.sql

### 6. Run migrations
python manage.py migrate

### 7. Start the server
python manage.py runserver

Visit http://127.0.0.1:8000
