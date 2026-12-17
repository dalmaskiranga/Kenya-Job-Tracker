import json
from pathlib import Path
from flask import Flask, render_template, request

app = Flask(__name__)
DATA_FILE = Path(__file__).parent/"detailed_jobs.json"


@app.route("/")
def home():

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        jobs = json.load(file)

    # Calculate dashboard statistics
    companies = set()
    locations = set()

    for job in jobs:
        companies.add(job["company"])
        locations.add(job["location"])

    # Search functionality
    search_term = request.args.get("search", "").strip().lower()

    filtered_jobs = []

    for job in jobs:
        if (
            search_term in job["title"].lower()
            or search_term in job["company"].lower()
            or search_term in job["location"].lower()
        ):
            filtered_jobs.append(job)

    return render_template(
        "index.html",
        jobs=filtered_jobs,
        search_term=search_term,
        total_jobs=len(jobs),
        total_companies=len(companies),
        total_locations=len(locations)
    )


if __name__ == "__main__":
    app.run(debug=True)