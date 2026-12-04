import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from database import dataframe

COLORS=["#6366f1","#8b5cf6","#10b981","#f59e0b","#ef4444","#06b6d4","#ec4899","#64748b"]
def show():
    st.title("Analytics")
    enroll=dataframe("SELECT DATE_FORMAT(admission_date,'%Y-%m') month,COUNT(*) students FROM students GROUP BY month ORDER BY month")
    courses=dataframe("SELECT c.course_name,COUNT(s.student_id) students FROM courses c LEFT JOIN students s ON s.course_id=c.course_id GROUP BY c.course_id ORDER BY students DESC")
    attendance=dataframe("SELECT attendance_date,ROUND(100*SUM(status='Present')/COUNT(*),1) rate FROM attendance GROUP BY attendance_date ORDER BY attendance_date")
    top=dataframe("SELECT s.name,ROUND(AVG(m.obtained_marks/m.total_marks*100),1) percentage FROM marks m JOIN students s ON s.student_id=m.student_id GROUP BY s.student_id ORDER BY percentage DESC LIMIT 10")
    grades=dataframe("SELECT CASE WHEN pct>=90 THEN 'A+' WHEN pct>=80 THEN 'A' WHEN pct>=70 THEN 'B' WHEN pct>=60 THEN 'C' WHEN pct>=50 THEN 'D' ELSE 'Needs Improvement' END grade,COUNT(*) count FROM (SELECT obtained_marks/total_marks*100 pct FROM marks) x GROUP BY grade")
    def chart(title,fn):
        st.subheader(title); fig,ax=plt.subplots(figsize=(7,3.2)); fn(ax); ax.grid(axis="y",alpha=.18); fig.tight_layout(); st.pyplot(fig,use_container_width=True); plt.close(fig)
    def enrollment(ax):
        if enroll.empty: ax.text(.5,.5,"No data",ha="center"); return
        ax.plot(enroll.month,enroll.students,marker="o",color=COLORS[0]); ax.set_ylabel("Students"); ax.tick_params(axis="x",rotation=35)
    def pie(ax):
        d=courses[courses.students>0]
        if d.empty: ax.text(.5,.5,"No enrollments",ha="center"); return
        ax.pie(d.students,labels=d.course_name,autopct="%1.0f%%",colors=COLORS[:len(d)],wedgeprops={"width":.42,"edgecolor":"white"},textprops={"fontsize":8})
    def bars(ax):
        if courses.empty: return
        ax.barh(courses.course_name[::-1],courses.students[::-1],color=COLORS[0]); ax.set_xlabel("Enrolled students")
    def att(ax):
        if attendance.empty: ax.text(.5,.5,"No attendance",ha="center"); return
        ax.plot(attendance.attendance_date,attendance.rate,color=COLORS[2]); ax.set_ylabel("Present (%)"); ax.set_ylim(0,100); ax.tick_params(axis="x",rotation=35)
    def topp(ax):
        if top.empty: ax.text(.5,.5,"No examination results",ha="center"); return
        ax.barh(top.name[::-1],top.percentage[::-1],color=COLORS[1]); ax.set_xlabel("Average percentage"); ax.set_xlim(0,100)
    def gpie(ax):
        if grades.empty: ax.text(.5,.5,"No marks",ha="center"); return
        ax.pie(grades['count'],labels=grades.grade,autopct="%1.0f%%",colors=COLORS[:len(grades)],textprops={"fontsize":8})
    left,right=st.columns(2)
    with left: chart("Student enrollment trend",enrollment); chart("Course enrollment",bars); chart("Top 10 students",topp)
    with right: chart("Students by course",pie); chart("Attendance analysis",att); chart("Grade distribution",gpie)
