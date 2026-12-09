// Run the Career Site Jobs Scraper on Apify and print the results.
//
//   npm install
//   APIFY_TOKEN=... node run_actor.mjs
//
// Actor: https://apify.com/viable_crewel/career-site-jobs-scraper
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

const run = await client.actor('viable_crewel/career-site-jobs-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} records`);

for (const item of items.slice(0, 10)) {
    console.log(item.company, '|', item.title, '|', item.location, '|', String(item.postedDate ?? '').slice(0, 60));
}

writeFileSync('results.json', JSON.stringify(items, null, 2));
console.log('Saved results.json');
