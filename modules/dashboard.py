import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from database import dashboard_stats,query

def show():
    from config import INSTITUTE_NAME
    st.title(f"Welcome back, Admin")
    st.caption(f"{INSTITUTE_NAME} · {pd.Timestamp.now().strftime('%A, %d %B %Y')}")
    s=dashboard_stats() or {}; a,b,c,d=st.columns(4)
    a.metric("Total students",s.get('total_students',0)); b.metric("Courses",s.get('total_courses',0)); c.metric("Average performance",f"{float(s.get('average_marks',0)):.1f}%"); d.metric("Attendance rate",f"{float(s.get('attendance_rate',0)):.1f}%")
    l,r=st.columns(2)
    enroll=query("SELECT DATE_FORMAT(admission_date,'%b %Y') month,COUNT(*) students FROM students GROUP BY YEAR(admission_date),MONTH(admission_date),month ORDER BY YEAR(admission_date),MONTH(admission_date)",many=True)
    with l:
        st.subheader("Enrollment overview")
        if enroll: st.line_chart(pd.DataFrame(enroll).set_index("month"),color="#6366f1")
        else: st.info("Registration data will appear here.")
    bycourse=query("SELECT c.course_name,COUNT(s.student_id) students FROM courses c LEFT JOIN students s ON s.course_id=c.course_id GROUP BY c.course_id ORDER BY students DESC",many=True)
    with r:
        st.subheader("Students by course")
        if bycourse: st.bar_chart(pd.DataFrame(bycourse).set_index("course_name"),color="#8b5cf6")
        else: st.info("Add courses to get started.")
    l,r=st.columns(2)
    with l:
        st.subheader("Top performers")
        top=query("SELECT s.name,ROUND(AVG(m.obtained_marks/m.total_marks*100),1) average FROM students s JOIN marks m ON m.student_id=s.student_id GROUP BY s.student_id ORDER BY average DESC LIMIT 5",many=True)
        st.dataframe(pd.DataFrame(top),hide_index=True,use_container_width=True) if top else st.info("No examination data yet.")
    with r:
        st.subheader("Recent registrations")
        recent=query("SELECT s.name,c.course_name,s.city,s.admission_date FROM students s LEFT JOIN courses c ON c.course_id=s.course_id ORDER BY s.admission_date DESC,s.student_id DESC LIMIT 5",many=True)
        st.dataframe(pd.DataFrame(recent),hide_index=True,use_container_width=True) if recent else st.info("No students registered yet.")
