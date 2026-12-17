
import re


def find_matching_jobs(jobs, tracked_roles, preferred_locations):

    matching_jobs = []

    for job in jobs:

        title = job["title"].lower()
        location = job["location"].lower()

        title_matches = any(
            re.search(
                r"\b" + re.escape(role.lower()) + r"\b",
                title
            )
            for role in tracked_roles
        )

        if "any" in preferred_locations:
            location_matches = True

        elif "kenya" in preferred_locations:
            location_matches = (
                location != "home based - worldwide"
                and location != "worldwide"
            )

        else:
            location_matches = (
                any(
                    preferred in location
                    for preferred in preferred_locations
                )
                or location == "kenya"
            )

        if title_matches and location_matches:
            matching_jobs.append(job)

    return matching_jobs


def find_new_jobs(matching_jobs, saved_jobs):

    existing_urls = set()

    for job in saved_jobs:
        existing_urls.add(job["listing_url"])

    new_jobs = []

    for job in matching_jobs:

        if job["url"] not in existing_urls:
            new_jobs.append(job)

    return new_jobs
