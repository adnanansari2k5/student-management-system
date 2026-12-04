"""Insert realistic demo data (8 courses, 50 students, 100 attendance, 100 marks). Run after schema.sql."""
import random
import sys
from pathlib import Path
from datetime import date, timedelta
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from database import execute, query
random.seed(42)
COURSES=[("Data Analytics","6 months",32000),("Python Development","8 months",42000),("Web Development","9 months",48000),("Cybersecurity","10 months",55000),("Cloud Computing","6 months",39000),("UI/UX Design","5 months",28000),("Artificial Intelligence","12 months",72000),("Digital Marketing","4 months",24000)]
FIRST="Aarav Vivaan Aditya Arjun Reyansh Ayaan Krishna Ishaan Shaurya Atharv Ananya Diya Aadhya Saanvi Pari Myra Riya Isha Kavya Meera Anika Nisha Neha Rahul Rohan Karan Priya Sneha Aditi Arnav Kabir Devansh Ishita Tanvi Pooja Simran Akash Varun Nikhil Yash Tara Zoya Fatima Sana Om Prisha Ved Avni".split()
LAST="Sharma Patel Kumar Singh Gupta Mehta Shah Verma Reddy Iyer Das Nair Joshi Kapoor Malhotra Rao Khan Chatterjee Bose Menon".split()
CITIES="Mumbai Delhi Bengaluru Hyderabad Chennai Pune Kolkata Ahmedabad Jaipur Lucknow Kochi Indore Surat Nagpur Bhopal".split()
def main():
    for c in COURSES:
        execute("INSERT IGNORE INTO courses(course_name,duration,fees) VALUES(%s,%s,%s)",c)
    courses=query("SELECT course_id FROM courses ORDER BY course_id LIMIT 8",many=True)
    if query("SELECT COUNT(*) n FROM students")["n"] == 0:
        for i in range(50):
            name=f"{FIRST[i%len(FIRST)]} {LAST[(i*7)%len(LAST)]}"
            email=f"student{i+1:02d}@example.edu.in"
            execute("INSERT INTO students(name,age,gender,phone,email,city,course_id,admission_date) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)",(name,18+i%12,["Female","Male","Prefer not to say"][i%3],f"+91 98{i%90:02d} 12{i%90:02d} {1000+i:04d}",email,CITIES[i%len(CITIES)],courses[i%len(courses)]["course_id"],date.today()-timedelta(days=random.randint(5,700))))
    students=query("SELECT student_id FROM students ORDER BY student_id LIMIT 50",many=True)
    for i in range(100):
        sid=students[i%len(students)]["student_id"]
        day=date.today()-timedelta(days=i%100)
        execute("INSERT IGNORE INTO attendance(student_id,attendance_date,status) VALUES(%s,%s,%s)",(sid,day,"Present" if i%5 else "Absent"))
        execute("INSERT IGNORE INTO marks(student_id,subject,total_marks,obtained_marks,exam_date) VALUES(%s,%s,100,%s,%s)",(sid,["Mathematics","Python","Database Systems","Communication Skills"][i%4],random.randint(38,100),day))
    print("Seed complete. Demo records inserted.")
if __name__=="__main__": main()
