# Kenya Job Tracker

A Python web scraping and job tracking application that collects job opportunities from Work.ke, filters vacancies by job role and location, identifies new listings, and displays them through a Flask web interface.


## 📸 Application Screenshots

### Dashboard
![Kenya Job Tracker Dashboard](screenshots/dashboard.png)

### Job Listings
![Job Listings](screenshots/job-listings.png)

### Search Results
![Search Results](screenshots/search-results.png)

## Features

- Scrapes publicly accessible job listings.
- Supports multiple job roles and locations.
- Extracts detailed job information.
- Detects and removes duplicate listings.
- Saves job records in JSON format.
- Identifies newly discovered vacancies.
- Provides a Flask-powered web dashboard.
- Searches jobs by title, company, and location.
- Displays dashboard statistics.

## Technologies Used

- Python
- Flask
- Requests
- BeautifulSoup
- HTML
- CSS
- JSON
- Git and GitHub

## Project Structure

```text
Kenya_Job_Tracker/
├── templates/
│   └── index.html
├── app.py
├── main.py
├── scraper.py
├── job_matcher.py
├── detailed_jobs.json
├── requirements.txt
└── README.md
```

## Installation

1. Clone this repository.
2. Create a virtual environment:

   `python -m venv .venv`

3. Activate it on Windows:

   `.venv\Scripts\activate`

4. Install dependencies:

   `pip install -r requirements.txt`

## Running the Application

Run the scraper:

`python main.py`

Start the website:

`python app.py`

Open your browser and visit:

`http://127.0.0.1:5000/`

## Data Storage

Job records are stored locally in `detailed_jobs.json`.

## Project Purpose

This project was developed to practise Python programming, web scraping, data processing, automation, and web application development.

## Responsible Scraping

The scraper is intended for publicly accessible job listings. Website access rules, terms of service, and request limits should be respected.