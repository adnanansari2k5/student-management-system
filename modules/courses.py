import pandas as pd
import streamlit as st
from database import query, execute

def show():
    st.title("Courses")
    with st.expander("＋ Add course"):
        with st.form("new_course"):
            a,b,c=st.columns(3); name=a.text_input("Course name"); duration=b.text_input("Duration",placeholder="e.g. 6 months"); fees=c.number_input("Fees (₹)",0.0,step=1000.0)
            if st.form_submit_button("Create course",type="primary"):
                if not name.strip() or not duration.strip(): st.error("Course name and duration are required.")
                else:
                    try: execute("INSERT INTO courses(course_name,duration,fees) VALUES(%s,%s,%s)",(name.strip(),duration.strip(),fees)); st.success("Course added."); st.rerun()
                    except Exception as e: st.error(f"Could not create course: {e}")
    rows=query("SELECT c.course_id,c.course_name,c.duration,c.fees,COUNT(s.student_id) enrolled FROM courses c LEFT JOIN students s ON s.course_id=c.course_id GROUP BY c.course_id ORDER BY c.course_name",many=True)
    if not rows: st.info("No courses yet."); return
    st.dataframe(pd.DataFrame(rows),use_container_width=True,hide_index=True)
    st.subheader("Course enrollment")
    st.bar_chart(pd.DataFrame(rows).set_index("course_name")[["enrolled"]],color="#6366f1")
    with st.expander("Edit or delete a course"):
        selected=st.selectbox("Course",rows,format_func=lambda x:f"{x['course_name']} · {x['enrolled']} students")
        with st.form("edit_course"):
            a,b,c=st.columns(3); nm=a.text_input("Name",selected['course_name']); dur=b.text_input("Duration",selected['duration']); fee=c.number_input("Fees",min_value=0.0,value=float(selected['fees']),step=1000.0)
            if st.form_submit_button("Save changes"):
                try: execute("UPDATE courses SET course_name=%s,duration=%s,fees=%s WHERE course_id=%s",(nm.strip(),dur.strip(),fee,selected['course_id'])); st.success("Course updated."); st.rerun()
                except Exception as e: st.error(f"Could not update: {e}")
        if st.button("Delete course",key="course_delete"): st.session_state["delete_course_id"]=selected['course_id']
        if st.session_state.get("delete_course_id")==selected['course_id']:
            st.warning("Students enrolled in this course will remain, but become unassigned.")
            if st.button("Confirm course deletion",type="primary"):
                execute("DELETE FROM courses WHERE course_id=%s",(selected['course_id'],)); st.session_state.pop("delete_course_id",None); st.rerun()
