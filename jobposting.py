
postings = [
    "Data Analyst | Kathmandu | 60000 | python, sql, excel",
    " web developer|Pokhara|45000|html, css, javascript ",
    "ML Engineer | Lalitpur | 95000 | Python, Machine Learning, SQL"
]

my_skills = {"python", "sql", "html"}

jobs = []

# Process each job posting
for posting in postings:

    parts = posting.split("|")

    title = parts[0].strip().title()
    city = parts[1].strip().title()
    salary = int(parts[2].strip())

    # Convert ML Engineer correctly
    title = title.replace("Ml", "ML")

    skills = [skill.strip().lower()
              for skill in parts[3].split(",")]

    job = {
        "title": title,
        "city": city,
        "salary": salary,
        "skills": skills
    }

    jobs.append(job)

    # Count matching skills
    matches = 0

    for skill in skills:
        if skill in my_skills:
            matches = matches + 1

    print(title, city, "NPR", f"{salary:,}",
          "match", str(matches) + "/" + str(len(skills)))


# Find jobs requiring Python
python_jobs = []

for job in jobs:
    if "python" in job["skills"]:
        python_jobs.append(job["title"])

print("Jobs needing Python:", python_jobs)

# Find highest salary job
highest_job = max(jobs, key=lambda job: job["salary"])

print("Highest salary:", highest_job["title"])

# Print first title in capital letters
first_title = jobs[0]["title"].upper()

letters = len(first_title.replace(" ", ""))

print("Title in capitals:", first_title, "| letters:", letters)
