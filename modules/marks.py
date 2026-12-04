import pandas as pd
import streamlit as st
from database import query,execute
from utils.validation import validate_marks
from utils.helpers import grade

def show():
    st.title("Examination Marks")
    students=query("SELECT student_id,name FROM students ORDER BY name",many=True)
    if not students: st.info("Add students before entering results."); return
    with st.expander("＋ Record examination result",expanded=True):
        with st.form("mark_form"):
            a,b=st.columns(2); student=a.selectbox("Student",students,format_func=lambda s:s['name']); subject=b.text_input("Subject")
            c,d=st.columns(2); total=c.number_input("Total marks",min_value=1.0,value=100.0); obtained=d.number_input("Obtained marks",min_value=0.0,value=0.0); exam_date=a.date_input("Exam date")
            if st.form_submit_button("Save result",type="primary"):
                err=validate_marks(total,obtained)
                if not subject.strip(): st.error("Subject is required.")
                elif err: st.error(err)
                else:
                    try: execute("INSERT INTO marks(student_id,subject,total_marks,obtained_marks,exam_date) VALUES(%s,%s,%s,%s,%s) ON DUPLICATE KEY UPDATE total_marks=VALUES(total_marks),obtained_marks=VALUES(obtained_marks)",(student['student_id'],subject.strip(),total,obtained,exam_date)); st.success("Result saved."); st.rerun()
                    except Exception as e: st.error(f"Could not save result: {e}")
    rows=query("SELECT m.marks_id,s.name student,m.subject,m.total_marks,m.obtained_marks,m.exam_date,ROUND(100*m.obtained_marks/m.total_marks,1) percentage FROM marks m JOIN students s ON s.student_id=m.student_id ORDER BY m.exam_date DESC",many=True)
    if rows:
        df=pd.DataFrame(rows); df["grade"]=df.percentage.map(grade); df["status"]=df.percentage.map(lambda p:"Needs improvement" if p<50 else "On track")
        q=st.text_input("Filter results by student or subject")
        if q: df=df[df.student.str.contains(q,case=False,na=False)|df.subject.str.contains(q,case=False,na=False)]
        st.dataframe(df,use_container_width=True,hide_index=True)
        st.download_button("Export results CSV",df.to_csv(index=False).encode("utf-8-sig"),"examination_results.csv","text/csv")
        st.subheader("Student performance summary")
        st.dataframe(df.groupby("student",as_index=False).agg(average_percentage=("percentage","mean"),exams=("marks_id","count")).sort_values("average_percentage",ascending=False),use_container_width=True,hide_index=True)
