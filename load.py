import sqlite3
import pandas as pd

# Loading the cleaned jobs
df=pd.read_csv('cleaned_jobs.csv')

print(f"Loaded {len(df)} jobs from the cleaned CSV file.")
print(df.columns.tolist())
print(df.head(3))

# Creating the database and the 4 tables
conn = sqlite3.connect('jobs_market.db')
cursor = conn.cursor()

# Drop tables to avoid duplicates
cursor.execute('DROP TABLE IF EXISTS job_skills')
cursor.execute('DROP TABLE IF EXISTS jobs')
cursor.execute('DROP TABLE IF EXISTS skills')
cursor.execute('DROP TABLE IF EXISTS companies')
conn.commit()

# Table for companies
cursor.execute('''
    CREATE TABLE IF NOT EXISTS companies (
        company_id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_name TEXT UNIQUE
    )
''')
# Table for skills
cursor.execute('''
    CREATE TABLE IF NOT EXISTS skills (
        skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
        skill_name TEXT UNIQUE
    )
''')

# Table for jobs
cursor.execute('''
    CREATE TABLE IF NOT EXISTS jobs (
        job_id TEXT PRIMARY KEY,
        title TEXT,
        company_id INTEGER,
        date TEXT,
        location TEXT,
        description TEXT,
        salary_min INTEGER,
        salary_max INTEGER,
        url TEXT,
        FOREIGN KEY (company_id) REFERENCES companies(company_id)
    )
''')

# Table for job skills
cursor.execute('''
    CREATE TABLE IF NOT EXISTS job_skills (
        job_id TEXT,
        skill_id INTEGER,
        FOREIGN KEY (job_id) REFERENCES jobs(job_id),
        FOREIGN KEY (skill_id) REFERENCES skills(skill_id)
    )
''')

conn.commit()
print("All 4 tables created successfully")

# Inserting data into all tables
for index, row in df.iterrows():
    # Insert company and get id if not exists
    cursor.execute('''
        INSERT OR IGNORE INTO companies (company_name)
        VALUES (?)
    ''', (row['company'],))

    cursor.execute('SELECT company_id FROM companies WHERE company_name = ?', 
                   (row['company'],))
    company_id = cursor.fetchone()[0]

     # Insert the job
    cursor.execute('''
        INSERT OR IGNORE INTO jobs 
        (job_id, title, company_id, date, location, description, salary_min, salary_max, url)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (str(row['id']), row['title'], company_id, row['date'], 
          row['location'], row['description'], row['salary_min'], 
          row['salary_max'], row['url']))

    # Insert skills and connect them to the job
    if pd.notna(row['tech_skills']) and row['tech_skills'] != '':
        skills_list = [s.strip() for s in row['tech_skills'].split(',')]
        
        for skill in skills_list:
            # Insert skill if it doesn't exist
            cursor.execute('''
                INSERT OR IGNORE INTO skills (skill_name)
                VALUES (?)
            ''', (skill,))
            
            # Get the skill's ID
            cursor.execute('SELECT skill_id FROM skills WHERE skill_name = ?', 
                          (skill,))
            skill_id = cursor.fetchone()[0]
            
            # Connect job to skill in job_skills table
            cursor.execute('''
                INSERT INTO job_skills (job_id, skill_id)
                VALUES (?, ?)
            ''', (str(row['id']), skill_id))

conn.commit()
print("Data inserted into all tables successfully")

# Checking by counting the number of rows in each table
cursor.execute('SELECT COUNT(*) FROM companies')
print(f"Companies: {cursor.fetchone()[0]}")

cursor.execute('SELECT COUNT(*) FROM skills')
print(f"Skills: {cursor.fetchone()[0]}")

cursor.execute('SELECT COUNT(*) FROM jobs')
print(f"Jobs: {cursor.fetchone()[0]}")

cursor.execute('SELECT COUNT(*) FROM job_skills')
print(f"Job-skill connections: {cursor.fetchone()[0]}")

conn.close()

# Testing JOIN query to check if relationships work
conn = sqlite3.connect('jobs_market.db')

test = pd.read_sql_query('''
    SELECT j.title, c.company_name
    FROM jobs j
    JOIN companies c ON j.company_id = c.company_id
    LIMIT 5
''', conn)

print("\nJOIN test — jobs with company names:")
print(test)

conn.close()