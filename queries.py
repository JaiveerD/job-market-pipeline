import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect('jobs_market.db')

print("Connected to the database and running queries.")

# Finding the most in-demand skills
q1 = pd.read_sql_query('''
    SELECT 
        s.skill_name,
        COUNT(*) as job_count,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 1) as pct_of_jobs
    FROM job_skills js
    JOIN skills s ON js.skill_id = s.skill_id
    GROUP BY s.skill_name
    ORDER BY job_count DESC
    LIMIT 15
''', conn)

print("Most in-demand skills:")
print(q1)


# Finding which companies are hiring the most
q2 = pd.read_sql_query('''
    SELECT 
        c.company_name,
        COUNT(*) as job_count,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 1) as pct_of_jobs
    FROM jobs j
    JOIN companies c ON j.company_id = c.company_id
    GROUP BY c.company_name
    ORDER BY job_count DESC
    LIMIT 10
''', conn)

print("Top 10 companies hiring the most:")
print(q2)

# Finding the jobs with the most skills required
q3 = pd.read_sql_query('''
    SELECT 
        j.title,
        c.company_name,
        COUNT(js.skill_id) as skill_count
    FROM jobs j
    JOIN companies c ON j.company_id = c.company_id
    JOIN job_skills js ON j.job_id = js.job_id
    GROUP BY j.job_id
    ORDER BY skill_count DESC
    LIMIT 10
''', conn)

print("Jobs with the most skills required:")
print(q3)

# Finding the most common skill combinations
q4 = pd.read_sql_query('''
    SELECT 
        s1.skill_name as skill_1,
        s2.skill_name as skill_2,
        COUNT(*) as times_together
    FROM job_skills js1
    JOIN job_skills js2 ON js1.job_id = js2.job_id AND js1.skill_id < js2.skill_id
    JOIN skills s1 ON js1.skill_id = s1.skill_id
    JOIN skills s2 ON js2.skill_id = s2.skill_id
    GROUP BY s1.skill_name, s2.skill_name
    ORDER BY times_together DESC
    LIMIT 10
''', conn)

print("Most common skill combinations:")
print(q4)

# Finding the percentage of jobs that require both Python and SQL
q5 = pd.read_sql_query('''
    SELECT 
        COUNT(*) as jobs_requiring_both,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 1) as pct_of_all_jobs
    FROM jobs j
    WHERE j.job_id IN (
        SELECT js.job_id FROM job_skills js
        JOIN skills s ON js.skill_id = s.skill_id
        WHERE s.skill_name = 'python'
    )
    AND j.job_id IN (
        SELECT js.job_id FROM job_skills js
        JOIN skills s ON js.skill_id = s.skill_id
        WHERE s.skill_name = 'sql'
    )
''', conn)

print("Jobs requiring both Python and SQL:")
print(q5)