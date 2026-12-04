import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from database import query, execute

def show():
    st.title("Attendance")
    courses=query("SELECT course_id,course_name FROM courses ORDER BY course_name",many=True)
    opts={"All courses":None,**{c['course_name']:c['course_id'] for c in courses}}
    a,b=st.columns(2); day=a.date_input("Attendance date"); course=b.selectbox("Course filter",list(opts)); cid=opts[course]
    students=query("SELECT student_id,name FROM students WHERE (%s IS NULL OR course_id=%s) ORDER BY name",(cid,cid),many=True)
    if not students: st.info("No students found. Add students first."); return
    existing=query("SELECT student_id,status FROM attendance WHERE attendance_date=%s",(day,),many=True); status_by={r['student_id']:r['status'] for r in existing}
    with st.form("attendance_form"):
        st.caption("Select each student's status. Unmarked students default to Present.")
        selections={}
        cols=st.columns(2)
        for i,s in enumerate(students):
            with cols[i%2]: selections[s['student_id']]=st.selectbox(s['name'],["Present","Absent"],index=0 if status_by.get(s['student_id'],"Present")=="Present" else 1,key=f"att_{s['student_id']}")
        if st.form_submit_button("Save attendance",type="primary"):
            try:
                for sid,status in selections.items(): execute("INSERT INTO attendance(student_id,attendance_date,status) VALUES(%s,%s,%s) ON DUPLICATE KEY UPDATE status=VALUES(status)",(sid,day,status))
                st.success("Attendance saved."); st.rerun()
            except Exception as e: st.error(f"Save failed: {e}")
    history=query("SELECT a.attendance_date,COUNT(*) total,SUM(a.status='Present') present FROM attendance a JOIN students s ON s.student_id=a.student_id WHERE (%s IS NULL OR s.course_id=%s) GROUP BY a.attendance_date ORDER BY a.attendance_date DESC LIMIT 30",(cid,cid),many=True)
    total=query("SELECT COUNT(*) n,SUM(status='Present') p FROM attendance a JOIN students s ON s.student_id=a.student_id WHERE (%s IS NULL OR s.course_id=%s)",(cid,cid))
    present=int(total['p'] or 0); n=int(total['n'] or 0)
    x,y,z=st.columns(3); x.metric("Recorded sessions",n); y.metric("Present",present); z.metric("Attendance rate",f"{present/n*100:.1f}%" if n else "—")
    if history:
        hist=pd.DataFrame(history).sort_values("attendance_date"); hist["rate"]=100*hist.present/hist.total
        fig,ax=plt.subplots(figsize=(9,3)); ax.plot(hist.attendance_date,hist.rate,color="#6366f1",marker="o"); ax.set_ylabel("Present (%)"); ax.set_ylim(0,100); ax.grid(alpha=.2); fig.tight_layout(); st.pyplot(fig); plt.close(fig)
        st.dataframe(pd.DataFrame(history),use_container_width=True,hide_index=True)
