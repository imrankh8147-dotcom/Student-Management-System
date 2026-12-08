import streamlit as st

# student management system
# made by: (your name)

st.set_page_config(page_title="Student Management System", page_icon="🎓")

# blue title box and blue buttons
st.markdown("""
<style>
.title {background: linear-gradient(90deg, #1e3c72, #2a5298); color: white; padding: 18px;
        border-radius: 12px; text-align: center; font-size: 32px; font-weight: bold;}
div.stButton > button {background-color: #2a5298; color: white; border-radius: 8px; padding: 6px 24px;}
</style>
""", unsafe_allow_html=True)

# keep data in session_state so it is not lost after every click
if "students" not in st.session_state:
    st.session_state.students = []
students = st.session_state.students


# find a student using student id
def find(sid):
    for s in students:
        if s["Student ID"] == sid:
            return s


st.markdown('<div class="title">🎓 Student Management System</div>', unsafe_allow_html=True)
st.write("")

st.sidebar.title("📋 Menu")
menu = st.sidebar.radio("Choose an option", ["➕ Add Student", "👀 View Students", "🔍 Search Student",
                                             "✏️ Update Student", "🗑️ Delete Student"])
st.sidebar.markdown("---")
st.sidebar.info("Total students: " + str(len(students)))
st.subheader(menu)

# add student
if menu == "➕ Add Student":
    c1, c2 = st.columns(2)
    sid = c1.text_input("Student ID")
    name = c2.text_input("Student Name")
    gender = c1.selectbox("Gender", ["Male", "Female", "Other"])
    email = c2.text_input("Email ID")
    course = c1.text_input("Course Name")
    city = c2.text_input("City")
    phone = st.text_input("Phone Number")

    if st.button("Add"):
        if sid == "" or name == "":
            st.error("Please fill Student ID and Student Name")
        elif find(sid):
            st.error("Student ID already there!")
        elif "@" not in email:
            st.error("Please enter a correct Email ID")
        elif not phone.isdigit() or len(phone) != 10:
            st.error("Phone Number must be 10 digits")
        else:
            students.append({"Student ID": sid, "Student Name": name, "Gender": gender,
                             "Email ID": email, "Course Name": course, "City": city, "Phone Number": phone})
            st.success("Student added")

# view all students
elif menu == "👀 View Students":
    if len(students) == 0:
        st.warning("No students found")
    else:
        st.dataframe(students, use_container_width=True)

# search student
elif menu == "🔍 Search Student":
    sid = st.text_input("Enter Student ID to search")
    if st.button("Search"):
        s = find(sid)
        if s:
            st.success("Student found")
            cols = st.columns(2)
            for n, key in enumerate(["Student Name", "Gender", "Course Name", "City", "Phone Number"]):
                cols[n % 2].metric(key, s[key])
            st.write("📧 Email ID:", s["Email ID"])
        else:
            st.error("Student not found")

# update student
elif menu == "✏️ Update Student":
    sid = st.text_input("Enter Student ID")
    field = st.selectbox("What do you want to update?",
                         ["Student Name", "Gender", "Email ID", "Course Name", "City", "Phone Number"])
    if field == "Gender":
        new = st.selectbox("Select new gender", ["Male", "Female", "Other"])
    else:
        new = st.text_input("Enter new value")

    if st.button("Update"):
        s = find(sid)
        if not s:
            st.error("Student not found")
        elif field == "Phone Number" and (not new.isdigit() or len(new) != 10):
            st.error("Phone Number must be 10 digits")
        else:
            s[field] = new
            st.success(field + " updated")

# delete student
elif menu == "🗑️ Delete Student":
    sid = st.text_input("Enter Student ID to delete")
    if st.button("Delete"):
        s = find(sid)
        if s:
            students.remove(s)
            st.success("Student deleted")
        else:
            st.error("Student not found")