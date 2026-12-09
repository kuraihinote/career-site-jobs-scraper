# Career Site Jobs Scraper — Python & Node.js examples

Get jobs from company careers pages on 14 applicant tracking systems (Greenhouse, Lever, Ashby, Workday, Oracle Recruiting Cloud, Taleo, SmartRecruiters, Workable, Recruitee, Personio, Teamtailor, Rippling, BambooHR, Breezy HR) — as JSON, CSV or Excel — by calling the **[Career Site Jobs Scraper](https://apify.com/viable_crewel/career-site-jobs-scraper)** on Apify from your own code.

This repository contains ready-to-run **Python** and **Node.js** examples. The scraper itself runs in the Apify cloud: no browser, proxies or servers to manage on your side.

[![Run on Apify](https://img.shields.io/badge/Run%20on-Apify-blue)](https://apify.com/viable_crewel/career-site-jobs-scraper)

## What you can do with it

- Build a job board or job aggregator from company career pages
- Track hiring at target accounts (sales intelligence)
- Salary and remote-work research
- Feed jobs into Google Sheets, Airtable, a database or an LLM

## Quick start (no code)

1. Open the Actor: **https://apify.com/viable_crewel/career-site-jobs-scraper**
2. Click **Try for free** — the input is prefilled, so one click on **Start** shows real results in seconds.
3. Export the results as CSV, Excel or JSON.

## Quick start (code)

Get your API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations).

**Python** ([examples/python/run_actor.py](examples/python/run_actor.py))

```bash
cd examples/python
pip install -r requirements.txt
export APIFY_TOKEN=your_token   # Windows PowerShell: $env:APIFY_TOKEN="your_token"
python run_actor.py
```

**Node.js** ([examples/node/run_actor.mjs](examples/node/run_actor.mjs))

```bash
cd examples/node
npm install
export APIFY_TOKEN=your_token
node run_actor.mjs
```

**cURL** — run and get the results as CSV in one request:

```bash
curl -X POST "https://api.apify.com/v2/acts/viable_crewel~career-site-jobs-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN&format=csv" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://job-boards.greenhouse.io/airbnb"}, {"url": "https://jobs.lever.co/palantir"}, {"url": "https://jobs.ashbyhq.com/openai"}], "maxJobsPerCompany": 50}'
```

## Example input

```json
{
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
```

## Input reference

| Field | Type | Description |
|---|---|---|
| `startUrls` | array | One careers page per company, on any supported platform, mixed freely: Workday (https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite), Greenhouse (http… |
| `searchText` | string | Optional, e.g. "data engineer". Workday and SmartRecruiters use their own site search; on the other platforms a job matches when every word appears in its title… |
| `locationFilter` | array | Optional. Keep only jobs where any location (or the country) contains one of these texts, case-insensitive, e.g. "Remote", "Germany", "London". Multiple values … |
| `departmentFilter` | array | Optional. Keep only jobs whose department or team contains one of these texts, e.g. "Engineering", "Sales". Multiple values = any of them. Workday career sites … |
| `remoteOnly` | boolean | Keep only jobs the site marks as remote (workplace type Remote, or Remote in the location). |
| `postedWithinDays` | integer | Optional. Keep only jobs posted in the last N days (0 = today only). Workday only shows "Posted 30+ Days Ago" in its listing, so for windows above 30 days keep … |
| `includeDetails` | boolean | Workday, SmartRecruiters, Rippling, BambooHR, Breezy HR, Oracle and Taleo need one extra request per job for the description (and, on Workday, all locations and… |
| `maxJobsPerCompany` | integer | Stop after saving this many jobs for each company. |
| `onlyNewJobs` | boolean | Remember the job IDs saved for each company (in the named key-value store "career-site-jobs-scraper-state" in your account) and output only jobs not seen in pre… |
| `maxConcurrency` | integer | How many requests run at once across all companies. The default is fast and polite; lower it if you see HTTP 429 warnings. |

## Example output (one record)

```json
{
  "company": "OpenAI",
  "platform": "Ashby",
  "title": "Technical Program Manager, Compute Infrastructure",
  "jobId": "8fb1615c-34bf-47c4-a1d1-b7b2f836bbd3",
  "url": "https://jobs.ashbyhq.com/openai/8fb1615c-34bf-47c4-a1d1-b7b2f836bbd3",
  "applyUrl": "https://jobs.ashbyhq.com/openai/8fb1615c-34bf-47c4-a1d1-b7b2f836bbd3/application",
  "location": "San Francisco",
  "locations": [
    "San Francisco"
  ],
  "country": "United States",
  "countryCode": "US",
  "remote": false,
  "workplaceType": "Hybrid",
  "employmentType": "Full-time",
  "department": "Technical Program Management",
  "team": "Technical Program Management",
  "postedDate": "2026-11-05",
  "postedDateIsEstimate": false,
  "salaryMin": 207000,
  "salaryMax": 285000,
  "salaryCurrency": "USD",
  "salaryPeriod": "year",
  "salaryText": "$207K - $285K",
  "description": "ABOUT THE TEAM\n\nThe Compute Infrastructure team runs ...",
  "descriptionHtml": "<h3><strong>About the Team</strong></h3>...",
  "detailsFetched": true,
  "careersUrl": "https://jobs.ashbyhq.com/openai",
  "scrapedAt": "2026-12-08T13:30:11+00:00"
}
```

## n8n workflow

Ready-to-import n8n workflow using the official Apify node (`@apify/n8n-nodes-apify`):

- [New Greenhouse, Lever and Ashby jobs to Slack daily](workflows/n8n/career-site-jobs-to-slack.json)

In n8n: **Workflows > Import from file**, add your Apify API credential, then follow the sticky note. No keys are stored in the file.

## Make scenario

Make blueprint (Apify "Watch Actor Runs" > "Get Dataset Items" > Google Sheets "Add a Row"):

- [career-site-jobs-scraper.blueprint.json](workflows/make/career-site-jobs-scraper.blueprint.json)

In Make: create a scenario, then **... > Import Blueprint**, pick the file, connect your own Apify and Google accounts and choose the sheet. No keys are stored in the file.

## Pricing

Pay per result: **$2.00 per 1,000 jobs**, plus a tiny start fee. No subscription; failed sources cost nothing. New Apify accounts get free monthly credit to try it.

## More

- Full documentation and live runs: **https://apify.com/viable_crewel/career-site-jobs-scraper**
- Works with n8n, Make, Zapier, Google Sheets, webhooks and the Apify MCP server for AI agents.
- Issues with the scraper itself: open an issue on the [Actor page](https://apify.com/viable_crewel/career-site-jobs-scraper/issues).

## License

The example code in this repository is MIT licensed.
