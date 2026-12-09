"""Run the Career Site Jobs Scraper on Apify and print the results.

    pip install apify-client
    APIFY_TOKEN=... python run_actor.py

Actor: https://apify.com/viable_crewel/career-site-jobs-scraper
"""
import csv
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "startUrls": [
        {
            "url": "https://job-boards.greenhouse.io/airbnb"
        },
        {
            "url": "https://jobs.lever.co/palantir"
        },
        {
            "url": "https://jobs.ashbyhq.com/openai"
        }
    ],
    "maxJobsPerCompany": 50
}

run = client.actor("viable_crewel/career-site-jobs-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} records")

for item in items[:10]:
    print(item.get("company"), "|", item.get("title"), "|", item.get("location"), "|", str(item.get("postedDate"))[:60])

# Save everything to CSV
if items:
    keys = sorted({k for item in items for k in item})
    with open("results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for item in items:
            writer.writerow({k: item.get(k) for k in keys})
    print("Saved results.csv")
