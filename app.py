import streamlit as st

# Page Settings
st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

# FAQ Database
faq_data = {
    "what is artificial intelligence":
        "Artificial Intelligence (AI) is the simulation of human intelligence by machines.",

    "what is machine learning":
        "Machine Learning is a branch of AI that allows systems to learn from data.",

    "what is python":
        "Python is a high-level programming language widely used in AI and web development.",

    "what is streamlit":
        "Streamlit is a Python framework used to create interactive web applications.",

    "what is codealpha":
        "CodeAlpha is a company that provides internships and project-based learning opportunities.",

    "what is data science":
        "Data Science is the process of extracting useful insights from data.",

    "what is deep learning":
        "Deep Learning is a subset of Machine Learning based on neural networks.",

    "what is chatbot":
        "A chatbot is a software application that can simulate conversations with users.",

    "what is cloud computing":
        "Cloud Computing provides computing services over the internet.",

    "what is cybersecurity":
        "Cybersecurity is the practice of protecting systems and data from attacks."
}

# Title
st.title("🤖 FAQ Chatbot")
st.write("Ask any question from the FAQ list below.")

# FAQ List
with st.expander("📋 Available Questions"):
    for question in faq_data.keys():
        st.write("•", question.title())

# Session State
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Input Box
user_input = st.text_input("Enter your question:")

# Search Function
def get_answer(question):
    question = question.lower().strip()

    if question in faq_data:
        return faq_data[question]

    for key in faq_data:
        if question in key or key in question:
            return faq_data[key]

    return "Sorry, I couldn't find an answer for that question."

# Ask Button
if st.button("Ask"):

    if user_input:

        answer = get_answer(user_input)

        st.session_state.chat_history.append(
            ("You", user_input)
        )

        st.session_state.chat_history.append(
            ("Bot", answer)
        )

# Display Chat History
if st.session_state.chat_history:

    st.subheader("💬 Chat History")

    for sender, message in st.session_state.chat_history:

        if sender == "You":
            st.markdown(
                f"""
                <div style="
                background-color:#1E3A8A;
                padding:10px;
                border-radius:10px;
                margin:5px;">
                <b>{sender}:</b> {message}
                </div>
                """,
                unsafe_allow_html=True
            )

        else:
            st.markdown(
                f"""
                <div style="
                background-color:#14532D;
                padding:10px;
                border-radius:10px;
                margin:5px;">
                <b>{sender}:</b> {message}
                </div>
                """,
                unsafe_allow_html=True
            )

# Sidebar
st.sidebar.title("About Project")

st.sidebar.info(
    """
    FAQ Chatbot Project

    Technologies Used:
    - Python
    - Streamlit

    Features:
    - FAQ Question Answering
    - Chat History
    - User Friendly Interface
    """
)

# Footer
st.markdown("---")
st.caption("CodeAlpha AI Internship - Task 2 FAQ Chatbot")