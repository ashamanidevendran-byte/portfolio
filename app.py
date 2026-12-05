import streamlit as st 
st.set_page_config(
    page_title="My Portfolio|Ashamani",

    
    layout="wide"
)
st.title("My Portfolio")
st.caption("Ashamani Paramshivam Devendran|Bsc Data Science Student")
st.sidebar.title("Navigation")
menu={"Home":"Home","About Me":"About Me","Skills":"Skills","Project":"Project","Contact":"Contact"
}
selected=st.sidebar.radio(
    "Go to",
    list(menu.keys()),
    key="portfolio_navigation"
    )
page=menu[selected]
if page=="Home":
    st.title("Hello,I'm Ashamani!")
    st.subheader("Bsc data Science Student")
    st.write(
        "I'm interested in technology, data and solving real-world problems."
        "I'm building my skills step by step through learning and academic projects."
        )
    st.info("Welcome to my personal portfolio.")
    col1,col2=st.columns(2)
    with col1:
        st.metric("Field","Data Science")
    with col2:
        st.metric("Current focus","Python & Data")
elif page=="About Me":
    st.header("About Me")
    st.write(
        "I'm pursuing a Bsc in Data Science at S.K.College of Science and Commerce."
        "I enjoy learning how data can be organised, understood and used to solve problems."
)
    st.write("**Education:**Bsc Data Science")
    st.write("**College:**S.K. College of Science and Commerce")
    st.write("**Location**Panvel,Maharashtra")
    st.write("**Languages:**Tamil,Hindi,Marathi,English")

elif page=="Skills":
    st.header("My Skills")
    st.write("These are the skills I am currently learning and practising.")
    skills={
        "Python":"Programming fundamentals",
        "Excel":"Spreadsheets and formulas",
        "Pandas":"Basic data handling",
        "Data Science":"Foundation data concepts"
        }
    for skill, description in skills.items():
        st.subheader(skill)
        st.write(description)
        st.progress(0.35)
elif page=="Projects":
    st.header("My Project")
    with st.container(border=True):
        st.subheader("AI-Based Traffic Signal Concept")
        st.write(
            "An academic smart-city concept exploring how an approuching emergency"
            "vehicle could be prioritised to improve traffic flow."
            )
        st.caption("Update these descriptions with your final results and project links.")
elif page=="Contact":
    st.header("Contact Me")
    st.write("Have a learning opportunity,project idea or collaboration in mind? Send a message.")
    with st.form("contact_form"):
        visitor_name=st.text_input("Your name")
        visitor_email=st.text_input("Your email ID")
        visitor_message=st.text_area("Your message")
        submitted=st.form_submit_button("Submit")
        if submitted:
            if visitor_name.strip()and visitor_email.strip()and visitor_message.strip():
                st.success(
                    "Thank you! This demo received your message in this session."
                    "To receive messages by email, connect a form or email service."
                    )
else:
    st.warning("Please complete all fields.")
    st.divider()
    st.caption("2026 Ashamani|My Portfolio")





