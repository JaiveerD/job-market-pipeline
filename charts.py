import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

conn = sqlite3.connect('jobs_market.db')
sns.set_style("whitegrid")

print("Creating charts...")

# Chart 1 - most in demand skills
q1 = pd.read_sql_query('''
    SELECT s.skill_name, COUNT(*) as job_count,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 1) as pct_of_jobs
    FROM job_skills js
    JOIN skills s ON js.skill_id = s.skill_id
    GROUP BY s.skill_name
    ORDER BY job_count DESC
    LIMIT 15
''', conn)

plt.figure(figsize=(12, 7))
sns.barplot(data=q1, x='pct_of_jobs', y='skill_name', color='darkorange')
plt.title("Most In-Demand Skills in Data Job Market (2026)", fontsize=16)
plt.xlabel("Percentage of Jobs (%)")
plt.ylabel("Skills")
plt.savefig('chart1_top_skills.png')
plt.close()


# Chart 2 - top hiring companies
q2 = pd.read_sql_query('''
    SELECT c.company_name, COUNT(*) as job_count
    FROM jobs j
    JOIN companies c ON j.company_id = c.company_id
    GROUP BY c.company_name
    ORDER BY job_count DESC
    LIMIT 10
''', conn)

plt.figure(figsize=(12, 6))
sns.barplot(data=q2, x='job_count', y='company_name', color='skyblue')
plt.title("Top 10 Companies Hiring For Data Jobs in 2026", fontsize=14)
plt.xlabel("Number of Job Postings")
plt.ylabel("Companies")
plt.savefig('chart2_top_companies.png')
plt.close()


# Chart 3 - jobs requiring most skills
q3 = pd.read_sql_query('''
    SELECT j.title, COUNT(*) as skill_count
    FROM job_skills js
    JOIN jobs j ON js.job_id = j.job_id
    GROUP BY js.job_id
    ORDER BY skill_count DESC
    LIMIT 10
''', conn)

plt.figure(figsize=(12, 6))
sns.barplot(data=q3, x='skill_count', y='title', color='lightgreen', errorbar=None)
plt.title("Top 10 Data Jobs Requiring the Most Skills in 2026", fontsize=14)
plt.xlabel("Number of Skills Required")
plt.ylabel("Job Title")
plt.savefig('chart3_top_skilled_jobs.png')
plt.close()


# Chart 4 - most common skill combinations
q4 = pd.read_sql_query('''
    SELECT s1.skill_name || ' + ' || s2.skill_name as combination,
        COUNT(*) as times_together
    FROM job_skills js1
    JOIN job_skills js2 ON js1.job_id = js2.job_id AND js1.skill_id < js2.skill_id
    JOIN skills s1 ON js1.skill_id = s1.skill_id
    JOIN skills s2 ON js2.skill_id = s2.skill_id
    GROUP BY combination
    ORDER BY times_together DESC
    LIMIT 10
''', conn)

plt.figure(figsize=(12, 6))
sns.barplot(data=q4, x='times_together', y='combination', color='purple')
plt.title('Most Common Skill Combinations in Data Jobs 2026', fontsize=14)
plt.xlabel('Number of Jobs Requiring Both Skills')
plt.ylabel('Skill Combination')
plt.savefig('chart4_skill_combos.png')
plt.close()


# Chart 5 - Python vs SQL vs both
skills_comparison = pd.DataFrame({
    'requirement': ['Python only', 'SQL only', 'Both Python + SQL'],
    'pct': [17.1, 31.4, 14.3]
})

plt.figure(figsize=(8, 5))
sns.barplot(data=skills_comparison, x='requirement', y='pct',
            hue='requirement', palette=['steelblue', 'darkorange', 'green'], legend=False)
plt.title('Python vs SQL vs Both Required For Data Jobs 2026', fontsize=14)
plt.xlabel('Requirement')
plt.ylabel('% of Job Postings')
for i, row in skills_comparison.iterrows():
    plt.text(i, row['pct'] + 0.5, f"{row['pct']}%", ha='center', fontsize=10)
plt.savefig('chart5_python_vs_sql.png')
plt.close()


conn.close()
print("All charts saved successfully.")
