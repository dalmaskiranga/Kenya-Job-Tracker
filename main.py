
from scraper import (
    scrape_jobs,
    fetch_job_details,
    load_saved_jobs,
    save_jobs
)

from job_matcher import (
    find_matching_jobs,
    find_new_jobs
)


project_name = "Kenya Job Tracker"
country = "Kenya"
purpose = "Find Job Opportunities in Kenya"


job_roles = [
    "IT Lab Technician",
    "IT Support",
    "IT Technician",
    "Junior Web Developer",
    "Python Developer",
    "Software Developer",
    "Software Engineer",
    "Data Analyst",
    "Driver"
]


def welcome_message():

    print("\n==============================")
    print("WELCOME TO KENYA JOB TRACKER!")
    print("==============================")
    print("Find job opportunities across Kenya")


def display_project_info():

    print("\nProject name:", project_name)
    print("Country:", country)
    print("Purpose:", purpose)


def display_job_roles():

    print("\n--- Job Roles Being Tracked ---")

    for role in job_roles:
        print("-", role)

    print("\nTotal job roles:", len(job_roles))


def add_job_role():

    new_role = input(
        "\nEnter an additional job role to track (or press Enter to skip): "
    ).strip().title()

    if not new_role:
        print("No additional role added.")

    elif new_role.lower() in [role.lower() for role in job_roles]:
        print("This job role is already being tracked.")

    else:
        job_roles.append(new_role)
        print(new_role, "has been added successfully!")


def main():

    welcome_message()
    display_project_info()
    display_job_roles()
    add_job_role()

    # Load previously saved jobs
    saved_jobs = load_saved_jobs()

    # Collect current job listings
    scraped_jobs = scrape_jobs()

    print("\nTotal scraped jobs:", len(scraped_jobs))

    # Get preferred locations
    preferred_location = input(
        "\nWhere would you like to work? "
        "(Separate locations with commas): "
    ).strip()

    preferred_locations = [
        location.strip().lower()
        for location in preferred_location.split(",")
        if location.strip()
    ]

    # Find matching jobs
    matching_jobs = find_matching_jobs(
        scraped_jobs,
        job_roles,
        preferred_locations
    )

    # Identify new jobs
    new_jobs = find_new_jobs(
        matching_jobs,
        saved_jobs
    )

    print("\n--- Matching Jobs Summary ---")
    print("All matching jobs:", len(matching_jobs))
    print("New matching jobs:", len(new_jobs))

    # Display matching jobs
    for job in matching_jobs:

        print("\nJob Title:", job["title"])
        print("Company:", job["company"])
        print("Location:", job["location"])
        print("Application:", job["url"])
        print("--------------------")

    # Fetch details of new jobs
    detailed_jobs = fetch_job_details(new_jobs)

    # Update database
    saved_jobs.extend(detailed_jobs)

    save_jobs(saved_jobs)


if __name__ == "__main__":
    main()
