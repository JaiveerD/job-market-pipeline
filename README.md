# Job Market Analytics Pipeline

An automated data pipeline that scrapes 100+ daily job postings from the RemoteOK API, filters and cleans the data using custom validation logic,
extracts tech skills from job descriptions using keyword parsing, stores everything in a normalized 4-table SQLite database, 
and answers analytical questions about the data job market using SQL JOIN queries.

# What makes this different from a basic project
- Normalized relational database with 4 tables and foreign key relationships (companies, jobs, skills, job_skills)
- Custom spam filtering using 3 validation rules to remove fake postings
- Tech skill extraction from both tags and description text
- Multi-table SQL JOIN queries answering real market questions
- Fully automated — runs daily with no manual intervention

# Tech Stack
- Python
- pandas
- SQLite
- SQL
- Matplotlib
- Seaborn
- Requests

# Pipeline Architecture
extract.py → transform.py → load.py → queries.py → charts.py → main.py (runs all)

# Main Findings from the Data
- Excel appears in 82.9% of data job postings — far more than any other skill
- SQL appears in 31.4% of postings, Python in 17.1%
- Only 14.3% of jobs require both Python AND SQL simultaneously
- Git is the second most demanded skill at 51.4% of postings
- Data Science roles require the most skills on average — up to 17 per posting

# Questions Answered with SQL
- What are the 15 most in-demand tech skills across all job postings?
- Which companies are hiring the most for data roles?
- Which job titles require the most technical skills?
- Which skill combinations appear together most frequently?
- What percentage of jobs require Python and SQL simultaneously?

# Charts
![Top Skills](chart1_top_skills.png)
![Top Companies](chart2_top_companies.png)
![Most Skills Required](chart3_top_skilled_jobs.png)
![Skill Combinations](chart4_skill_combos.png)
![Python vs SQL](chart5_python_vs_sql.png)

# How to Run
1. Install dependencies: `pip install requests pandas matplotlib seaborn`
2. Run the full pipeline: `python main.py`


# Database Schema
- companies: company_id, company_name
- skills: skill_id, skill_name
- jobs: job_id, title, company_id, date, location, description, salary_min, salary_max, url
- job_skills: job_id, skill_id (junction table connecting jobs to skills)
