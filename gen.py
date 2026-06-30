import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

num_students = 500
terms = ['2023-Fall', '2024-Spring', '2024-Fall', '2025-Spring']
majors = ['Computer Science', 'Business Administration', 'Biology', 'Psychology', 'Mechanical Engineering']

# 1. Generate Demographics & Admissions (Bronze)
students = []
for i in range(1, num_students + 1): # what does this do? ans: This loop iterates from 1 to the total number of students (500 in this case). For each iteration, it generates a unique student ID by adding the loop index `i` to 100000, ensuring that student IDs start from "STU100001" and increment sequentially. The loop also creates a dictionary for each student with their demographics and admissions information, which is then appended to the `students` list.
    student_id = f"STU{100000 + i}" # what does this do? ans: This line generates a unique student ID for each student by concatenating the string "STU" with a number that starts at 100001 and increments by 1 for each student. For example, the first student will have the ID "STU100001", the second will have "STU100002", and so on, up to "STU100500" for the 500th student. This ensures that each student has a distinct identifier in the dataset.
    # Introduce messy data: 2% null high school GPAs
    hs_gpa = round(random.uniform(2.5, 4.0), 2) if random.random() > 0.02 else None
    
    students.append({
        "student_id": student_id,
        "name": f"Student_{i}",
        "cohort_term": "2023-Fall" if random.random() > 0.3 else "2024-Fall",
        "major": random.choice(majors),
        "high_school_gpa": hs_gpa,
        "financial_aid_status": random.choice(["Full Aid", "Partial Aid", "No Aid"])
    })

df_demographics = pd.DataFrame(students)
df_demographics.to_csv("demographics_admissions.csv", index=False)

# 2. Generate Academic Records & Engagement (Bronze)
academic_records = []
engagement_logs = []

for index, student in df_demographics.iterrows():
    stu_id = student['student_id']
    cohort = student['cohort_term']
    
    # Simple retention logic: lower GPA = higher chance to drop out
    gpa_modifier = 1.0 if pd.isna(student['high_school_gpa']) else student['high_school_gpa'] / 4.0
    dropout_chance = 0.15 + (1.0 - gpa_modifier) * 0.4 
    
    is_active = True
    
    for term_idx, term in enumerate(terms):
        # Skip terms before the student enrolled
        if cohort == "2024-Fall" and term in ['2023-Fall', '2024-Spring']:
            continue
        
        if not is_active:
            continue
            
        # Simulate dropout
        if random.random() < dropout_chance and term_idx > 0:
            is_active = False
            continue
            
        # Academic Records
        term_gpa = round(random.uniform(1.5, 4.0), 2)
        # Introduce a data quality issue: some credits earned are occasionally negative or null
        credits_earned = 12 if random.random() > 0.05 else (None if random.random() > 0.5 else -3)
        
        academic_records.append({
            "student_id": stu_id,
            "term": term,
            "credits_attempted": 15,
            "credits_earned": credits_earned,
            "term_gpa": term_gpa
        })
        
        # Engagement Logs (LMS logins, Library, Advisor)
        # Simulating an at-risk student: low GPA correlates with low LMS usage
        base_logins = int(term_gpa * 20) + random.randint(10, 30)
        
        # Introduce timestamp variability
        term_start = datetime(2023 + (term_idx // 2), 9 if "Fall" in term else 1, 1)
        
        for week in range(1, 16):
            log_date = term_start + timedelta(weeks=week) + timedelta(days=random.randint(0, 6))
            engagement_logs.append({
                "student_id": stu_id,
                "timestamp": log_date.strftime("%Y-%m-%d %H:%M:%S"),
                "lms_login_count": max(0, base_logins + random.randint(-10, 10)),
                "library_checkins": random.randint(0, 5),
                "advisor_meetings": 1 if random.random() > 0.85 else 0
            })

df_academic = pd.DataFrame(academic_records)
df_engagement = pd.DataFrame(engagement_logs)

df_academic.to_csv("academic_records.csv", index=False)
df_engagement.to_csv("engagement_logs.csv", index=False)

print("✅ Synthetic higher-education datasets successfully generated!")
