import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("job_market.db")
cursor = conn.cursor()

# Drop existing table if present
cursor.execute("DROP TABLE IF EXISTS jobs")

# Create SQL table for job market data
cursor.execute("""
CREATE TABLE jobs (
    job_id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT NOT NULL,
    skills TEXT NOT NULL,
    avg_salary_lpa REAL NOT NULL,
    top_cities TEXT NOT NULL,
    demand_level TEXT NOT NULL
)
""")

# Insert 15 Industry Job Roles
sample_jobs = [
    ("Data Analyst", "python, sql, excel, power bi, tableau, statistics, pandas", 6.5, "Bangalore, Pune, Noida, Hyderabad", "Very High"),
    ("Python Developer", "python, django, flask, sql, git, rest api, docker", 7.5, "Bangalore, Hyderabad, Pune, Chennai", "High"),
    ("Machine Learning Engineer", "python, machine learning, deep learning, sql, pandas, numpy, scikit-learn", 10.5, "Bangalore, Hyderabad, Gurgaon, Pune", "Very High"),
    ("Frontend Developer", "html, css, javascript, react, git, tailwind, typescript", 6.0, "Noida, Bangalore, Mumbai, Pune", "Moderate"),
    ("Business Analyst", "excel, sql, power bi, communication, agile, jira, data analysis", 7.0, "Mumbai, Bangalore, Pune, Gurgaon", "High"),
    ("Full Stack Developer", "html, css, javascript, react, node.js, python, sql, mongodb, git", 8.5, "Bangalore, Pune, Hyderabad, Noida", "Very High"),
    ("Data Engineer", "python, sql, spark, aws, etl, hadoop, airflow, docker", 9.5, "Bangalore, Hyderabad, Pune, Chennai", "Very High"),
    ("DevOps Engineer", "linux, docker, kubernetes, aws, ci/cd, git, terraform, jenkins", 9.0, "Bangalore, Pune, Hyderabad, Noida", "Very High"),
    ("Cloud Solutions Architect", "aws, azure, cloud computing, networking, docker, security, linux", 12.0, "Bangalore, Hyderabad, Mumbai, Gurgaon", "High"),
    ("Cyber Security Analyst", "network security, linux, python, penetration testing, siem, cryptography, firewall", 8.0, "Bangalore, Noida, Pune, Hyderabad", "High"),
    ("Android Developer", "java, kotlin, android studio, xml, firebase, rest api, git", 6.5, "Bangalore, Noida, Gurgaon, Pune", "Moderate"),
    ("Software Development Engineer (SDE)", "data structures, algorithms, c++, java, python, sql, git, system design", 9.5, "Bangalore, Hyderabad, Noida, Pune", "Very High"),
    ("Database Administrator (DBA)", "sql, mysql, postgresql, oracle, database tuning, backup, linux", 7.5, "Chennai, Bangalore, Pune, Mumbai", "Moderate"),
    ("AI & NLP Engineer", "python, nlp, spacy, transformers, deep learning, pytorch, machine learning", 11.0, "Bangalore, Hyderabad, Pune, Gurgaon", "Very High"),
    ("UI/UX Designer", "figma, adobe xd, wireframing, prototyping, user research, html, css", 5.8, "Bangalore, Mumbai, Pune, Delhi", "Moderate")
]

cursor.executemany("""
INSERT INTO jobs (role, skills, avg_salary_lpa, top_cities, demand_level)
VALUES (?, ?, ?, ?, ?)
""", sample_jobs)

conn.commit()
conn.close()
print("SQL Database updated with 15 Industry Job Roles!")