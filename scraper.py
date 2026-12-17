import requests
from bs4 import BeautifulSoup
import re
import json
import time

def remove_duplicate_saved_jobs(saved_jobs):

    unique_jobs = []
    seen_urls = set()

    for job in saved_jobs:

        url = job["listing_url"]

        if url not in seen_urls:
            unique_jobs.append(job)
            seen_urls.add(url)

    return unique_jobs


def scrape_jobs():

    scraped_jobs = []
    seen_pages = {}

    first_page_url = "https://work.ke/jobs"

    try:
        first_page_response = requests.get(
            first_page_url, timeout=15
        )
        first_page_response.raise_for_status()

    except requests.exceptions.RequestException as error:
        print("Could not retrieve the jobs page:", error)
        return []

    first_page_soup = BeautifulSoup(
        first_page_response.text, "html.parser"
    )

    # Discover the available pages

    pagination_links = first_page_soup.find_all(
        "a", href=True
    )

    page_numbers = [1]

    for link in pagination_links:

        href = link["href"]

        match = re.search(r"/jobs/page/(\d+)", href)

        if match:
            linked_page_number = int(match.group(1))
            page_numbers.append(linked_page_number)

    last_page = max(page_numbers)

    print("Last page discovered:", last_page)

    pages_visited = 1
    duplicate_pages = 0

    # Scrape the available pages

    for page_number in range(1, last_page + 1):

        if page_number == 1:
            soup = first_page_soup

        else:
            url = f"https://work.ke/jobs/page/{page_number}"

            print(f"\nScraping page {page_number}...")

            try:
                response = requests.get(url, timeout=15)
                response.raise_for_status()

                pages_visited += 1

                soup = BeautifulSoup(
                    response.text, "html.parser"
                )

            except requests.exceptions.RequestException as error:
                print("Could not retrieve page:", error)
                break

        job_cards = soup.find_all(
            "a", class_="job-tile"
        )

        if not job_cards:
            print("No more job listings found.")
            break

        page_urls = []

        for card in job_cards:

            href = card.get("href")

            if href and href.startswith("/jobs/"):
                page_urls.append(href)

        page_fingerprint = frozenset(page_urls)

        if page_fingerprint in seen_pages:

            original_page = seen_pages[page_fingerprint]

            print(
                f"Page {page_number} is identical to "
                f"page {original_page}. Skipping."
            )

            duplicate_pages += 1
            continue

        seen_pages[page_fingerprint] = page_number

        for card in job_cards:

            href = card.get("href")

            if not href or not href.startswith("/jobs/"):
                continue

            title_element = card.find("h3")
            meta_element = card.find(
                class_="job-tile-meta"
            )

            if not title_element or not meta_element:
                continue

            title = title_element.get_text(strip=True)

            meta = meta_element.get_text(" ", strip=True)

            parts = meta.split("·")

            if len(parts) < 2:
                continue

            company = parts[0].strip()
            location = parts[1].strip()

            job = {
                "title": title,
                "company": company,
                "location": location,
                "url": "https://work.ke" + href
            }

            scraped_jobs.append(job)

        print("Jobs found:", len(job_cards))

        time.sleep(1)

    # Remove duplicate listing URLs

    unique_jobs = []
    seen_urls = set()

    for job in scraped_jobs:

        if job["url"] not in seen_urls:
            unique_jobs.append(job)
            seen_urls.add(job["url"])

    print("\n--- Scraping Summary ---")
    print("Pages visited:", pages_visited)
    print("Unique pages processed:", len(seen_pages))
    print("Duplicate pages skipped:", duplicate_pages)
    print("Total listings collected:", len(scraped_jobs))
    print("Unique job listings:", len(unique_jobs))

    return unique_jobs


def fetch_job_details(new_jobs):

    detailed_jobs = []

    for selected_job in new_jobs:

        job_url = selected_job["url"]

        print("\nFetching details:", selected_job["title"])

        try:
            response = requests.get(job_url, timeout=15)
            response.raise_for_status()

            job_soup = BeautifulSoup(
                response.text, "html.parser"
            )

            title_element = job_soup.find("h1")

            if not title_element:
                print("Job title not found. Skipping.")
                continue

            job_title = title_element.get_text(strip=True)

            company = job_soup.find(
                "p", class_="job-employer"
            )

            category = job_soup.find(
                "p", class_="job-category"
            )

            company_name = (
                company.get_text(strip=True)
                if company else "Not stated"
            )

            job_category = "Not stated"
            salary = "Not stated"

            if category:
                category_parts = category.get_text(
                    " ", strip=True
                ).split("·")

                job_category = category_parts[0].strip()

                if len(category_parts) > 1:
                    salary = category_parts[1].strip()

            application_url = None

            for link in job_soup.find_all("a", href=True):

                link_text = link.get_text(" ", strip=True)

                if link_text == "View advert & apply":
                    application_url = link["href"]
                    break

            detailed_job = {
                "title": job_title,
                "company": company_name,
                "category": job_category,
                "salary": salary,
                "location": selected_job["location"],
                "listing_url": job_url,
                "application_url": application_url
            }

            detailed_jobs.append(detailed_job)

        except requests.exceptions.RequestException as error:
            print("Could not retrieve job details:", error)

    return detailed_jobs


def load_saved_jobs():

    try:
        with open("detailed_jobs.json", "r", encoding="utf-8") as file:
            saved_jobs = json.load(file)

        saved_jobs = remove_duplicate_saved_jobs(saved_jobs)

        print("Previously saved jobs:", len(saved_jobs))

        return saved_jobs

    except FileNotFoundError:
        print("No previous job records found. Starting fresh.")
        return []


def save_jobs(saved_jobs):

    saved_jobs = remove_duplicate_saved_jobs(saved_jobs)

    with open("detailed_jobs.json", "w", encoding="utf-8") as file:
        json.dump(saved_jobs, file, indent=4, ensure_ascii=False)

    print("\nDatabase updated successfully!")
    print("Total unique saved jobs:", len(saved_jobs))
