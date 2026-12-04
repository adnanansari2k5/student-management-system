import pandas as pd
import streamlit as st
from database import query, execute, get_students
from utils.validation import validate_student
from utils.helpers import initials

def show():
    st.title("Students")
    a,b=st.columns([4,1]); search=a.text_input("Search name, email or city",placeholder="Start typing…")
    courses=query("SELECT course_id,course_name FROM courses ORDER BY course_name",many=True)
    opts={"All courses":None,**{c['course_name']:c['course_id'] for c in courses}}
    course_name=b.selectbox("Course",list(opts)); rows=get_students(search,opts[course_name])
    with st.expander("＋ Add student",expanded=False):
        with st.form("add_student"):
            x,y=st.columns(2)
            name=x.text_input("Full name *"); age=y.number_input("Age *",5,100,18)
            gender=x.selectbox("Gender",["Female","Male","Non-binary","Prefer not to say"]); phone=y.text_input("Phone")
            email=x.text_input("Email *"); city=y.text_input("City"); course=y.selectbox("Course",["— Not assigned —"]+[c['course_name'] for c in courses]); adm=y.date_input("Admission date")
            submitted=st.form_submit_button("Save student",type="primary")
            if submitted:
                data=dict(name=name,age=age,email=email,phone=phone)
                errors=validate_student(data)
                if not courses: errors.append("Add a course before registering a student.")
                if errors: [st.error(e) for e in errors]
                else:
                    try:
                        cid=next((c['course_id'] for c in courses if c['course_name']==course),None)
                        execute("INSERT INTO students(name,age,gender,phone,email,city,course_id,admission_date) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)",(name.strip(),age,gender,phone.strip() or None,email.strip().lower(),city.strip() or None,cid,adm))
                        st.success("Student registered."); st.rerun()
                    except Exception as e: st.error(f"Could not save student (email may already exist): {e}")
    if not rows: st.info("No students match this search."); return
    st.caption(f"{len(rows)} student record(s)")
    df=pd.DataFrame(rows); df.insert(1,"Initials",df.name.map(initials)); st.dataframe(df[["student_id","Initials","name","email","course_name","city","admission_date"]],use_container_width=True,hide_index=True)
    st.download_button("Download filtered CSV",df.to_csv(index=False).encode("utf-8-sig"),"students.csv","text/csv")
    with st.expander("View / edit / delete a student"):
        choices={f"{r['student_id']} · {r['name']} ({r['email']})":r for r in rows}; key=st.selectbox("Select student",list(choices)); row=choices[key]
        left,right=st.columns(2)
        with left:
            st.markdown(f"**Student profile**  \nID `{row['student_id']}` · {row['course_name'] or 'No course'}  \n{row['city'] or 'City not set'} · Admitted {row['admission_date']}")
        with right:
            if st.button("Delete selected student",key="del_student"): st.session_state["confirm_student_delete"]=row['student_id']
        if st.session_state.get("confirm_student_delete")==row['student_id']:
            st.warning("Deleting the student also removes attendance and marks history.")
            c1,c2=st.columns(2)
            if c1.button("Confirm delete",type="primary"):
                execute("DELETE FROM students WHERE student_id=%s",(row['student_id'],)); st.session_state.pop("confirm_student_delete",None); st.success("Student and related records deleted."); st.rerun()
            if c2.button("Cancel",key="cancel_del"): st.session_state.pop("confirm_student_delete",None); st.rerun()
        with st.form("edit_student"):
            a,b=st.columns(2); nm=a.text_input("Name",row['name']); em=b.text_input("Email",row['email']); city=a.text_input("City",row['city'] or ""); age=b.number_input("Age",5,100,int(row['age']))
            selected=next((i for i,c in enumerate(courses) if c['course_id']==row['course_id']),-1)
            cn=a.selectbox("Course",["— Not assigned —"]+[c['course_name'] for c in courses],index=(selected+1 if selected>=0 else 0));
            if st.form_submit_button("Update student"):
                errs=validate_student(dict(name=nm,age=age,email=em))
                if errs: [st.error(e) for e in errs]
                else:
                    cid=next((c['course_id'] for c in courses if c['course_name']==cn),None)
                    try: execute("UPDATE students SET name=%s,email=%s,city=%s,age=%s,course_id=%s WHERE student_id=%s",(nm.strip(),em.strip().lower(),city.strip(),age,cid,row['student_id'])); st.success("Student updated."); st.rerun()
                    except Exception as e: st.error(f"Update failed: {e}")
