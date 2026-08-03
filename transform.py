import json
import pandas as pd
import re

# Loading the cleaned jobs
with open('raw_jobs.json', 'r') as f:
    jobs=json.load(f)

print(f"Raw jobs loaded:  {len(jobs)}")



# Tags for tech skills that are important
TECH_SKILLS = [
    'python', 'sql', 'aws', 'spark', 'pandas', 'docker', 'airflow',
    'kafka', 'dbt', 'snowflake', 'postgresql', 'mysql', 'mongodb',
    'azure', 'gcp', 'kubernetes', 'terraform', 'scala', 'java',
    'javascript', 'typescript', 'react', 'node', 'linux', 'git',
    'tableau', 'power bi', 'excel', 'machine learning', 'deep learning',
    'tensorflow', 'pytorch', 'scikit', 'nlp', 'data engineering',
    'data science', 'data analysis', 'etl', 'api', 'cloud'
]

# Function to decide if job is spam
def is_valid_job(job):
    position =job['position'].lower()
    description = job['description']
    tags = job['tags']

    if len(tags) == 0:
        return False
    if job['position'] == job['position'].upper() and len(job['position']) >10:
        return False
    if len(description) < 100:
        return False

    return True

# Function that extracts only tech skills from tags and description
def extract_skills(tags, description):
    found_skills =[]

    # Checking tags
    tag_lower =[t.lower() for t in tags]
    for skill in TECH_SKILLS:
        if skill in tag_lower:
            found_skills.append(skill)

 

    # Checking description
    desc_lower = description.lower()
    for skill in TECH_SKILLS:
        if skill in desc_lower and skill not in found_skills:
            found_skills.append(skill)

    
    return found_skills

# Filtering out spam
valid_jobs = [job for job in jobs if is_valid_job(job)]
print(f"Valid jobs after filtering: {len(valid_jobs)}")

# Extracting skills for each valid job
for job in valid_jobs:
    job['tech_skills'] = extract_skills(job['tags'], job['description'])

# Defining keywords related to tech job titles
TECH_TITLES = [
    'engineer', 'developer', 'data', 'analyst', 'scientist',
    'machine learning', 'ml', 'ai', 'backend', 'frontend',
    'devops', 'cloud', 'software', 'platform', 'analytics',
    'intelligence', 'architect', 'database', 'pipeline'
]


def is_tech_job(job):
    title_lower = job['position'].lower()
    
    # Must have at least one tech keyword in title
    has_tech_title = any(keyword in title_lower for keyword in TECH_TITLES)
    
    # Must have at least 2 tech skills
    has_enough_skills = len(job['tech_skills']) >= 2
    
    return has_tech_title and has_enough_skills

tech_jobs = [job for job in valid_jobs if is_tech_job(job)]
print(f"Tech jobs after title filter: {len(tech_jobs)}")

for job in tech_jobs[:3]:
    print(f"\nTitle: {job['position']}")
    print(f"Company: {job['company']}")
    print(f"Tech skills: {job['tech_skills']}")



# Function that cleans HTML tags 
def clean_description(text):
    # Remove tags like <p>, <br>, etc.
    text = re.sub(r'<[^>]+>', '', text)
    # Remove spam verification phrase
    text = re.sub(r'Please mention the word.*', '', text)
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Creating a clean DataFrame for the tech jobs
rows =[]
for job in tech_jobs:
    rows.append({
        'id': job['id'],
        'title': job['position'],
        'company': job['company'],
        'date': job['date'],
        'location': job['location'],
        'tech_skills': ', '.join(job['tech_skills']),
        'num_skills': len(job['tech_skills']),
        'description': clean_description(job['description']),
        'salary_min': job['salary_min'],
        'salary_max': job['salary_max'],
        'url': job['url']
    })

df = pd.DataFrame(rows)

# Convert date to datetime
df['date'] = pd.to_datetime(df['date'])

# Drop any remaining duplicates
df = df.drop_duplicates(subset='id')

print(f"\nFinal clean DataFrame: {df.shape}")
print(df[['title', 'company', 'tech_skills']].head(5))

# Save to CSV
df.to_csv('cleaned_jobs.csv', index=False)
print("\nSaved to cleaned_jobs.csv")

