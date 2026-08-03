import requests
import time
import json


print("Grabbing jobs from RemoteOK API")

# Calling the API
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get("https://remoteok.io/api?tag=data", headers=headers)
time.sleep(1)  # Sleep for 1 second to avoid hitting the API too quickly

# Parsing the JSON response
data = response.json()

jobs = data[1:]  # The first element is metadata, so skip it

print(f"Found {len(jobs)} jobs.")


# Extracting relevant fields from each job posting and cleaning the data
cleaned_jobs = []
for job in jobs:
    cleaned_jobs.append({
        'id': job.get('id', ''),
        'position': job.get('position', ''),
        'company': job.get('company', ''),
        'date': job.get('date', ''),
        'tags': job.get('tags', []),
        'description': job.get('description', ''),
        'location': job.get('location', ''),
        'salary_min': job.get('salary_min', 0),
        'salary_max': job.get('salary_max', 0),
        'url': job.get('url', '')
    })
# Saving the cleaned job postings to a JSON file
with open('raw_jobs.json', 'w') as f:
    json.dump(cleaned_jobs, f, indent=2)

print(f"Saved {len(cleaned_jobs)} cleaned job postings to 'raw_jobs.json'.")

# Printing the first 3 cleaned job postings
for job in cleaned_jobs[:3]:
    print(f"\nTitle: {job['position']}")
    print(f"Company: {job['company']}")
    print(f"Tags: {job['tags']}")
    print(f"Location: {job['location']}")



