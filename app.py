
import streamlit as st
from backend import generate_email
from datetime import datetime

# Page configuration
st.set_page_config(


    page_title="Priya's Email Generator Bot",
    page_icon="📧",
    layout="centered"
)


# =================================
# PASSWORD PROTECTION
# =================================

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:

    st.title("🔐 AI Email Generator Login")
    st.write("Please enter the app password to continue.")

    with st.form("login_form"):
        entered_password = st.text_input(
            "App Password",
            type="password"
        )

        login_button = st.form_submit_button("Login")

    if login_button:
        correct_password = st.secrets["APP_PASSWORD"]

        if entered_password == correct_password:
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Incorrect password. Please try again.")

    st.stop()

st.title("📧 Priya's Email Generator")
st.write("Generate professional emails using AI.")

# Initialize session state
if "email_history" not in st.session_state:
    st.session_state.email_history = []

if "generated_email" not in st.session_state:
    st.session_state.generated_email = None

# Email inputs
st.subheader("Email Details")

purpose = st.text_area(
    "What is the purpose of your email?",
    placeholder="Example: Requesting leave for two days"
)

col1, col2 = st.columns(2)

with col1:
    tone = st.selectbox(
        "Select Email Tone",
        ["Professional", "Formal", "Friendly", "Polite",
         "Apologetic", "Persuasive"]
    )

with col2:
    recipient = st.selectbox(
        "Recipient",
        ["Manager", "Client", "Colleague", "HR",
         "Customer", "Other"]
    )

email_length = st.selectbox(
    "Email Length",
    ["Short", "Medium", "Detailed"]
)

template = st.selectbox(
    "Choose Email Template",
    ["Formal", "Follow-up", "Leave Request",
     "Meeting Request", "Thank You", "Apology", "General"]
)

custom_instructions = st.text_area(
    "Additional Instructions (Optional)"
)

# Generate email
if st.button("Generate Email", type="primary"):

    if not purpose.strip():
        st.error("Please enter the purpose of your email.")

    else:
        try:
            api_key = st.secrets["OPENAI_API_KEY"]

            with st.spinner("Generating your email..."):

                result = generate_email(
                    purpose=purpose,
                    tone=tone,
                    recipient=recipient,
                    email_length=email_length,
                    template=template,
                    custom_instructions=custom_instructions,
                    api_key=api_key
                )

            st.session_state.generated_email = result

            st.session_state.email_history.insert(
                0,
                {
                    "subject": result["subject"],
                    "body": result["body"],
                    "created_at": datetime.now().strftime(
                        "%d-%m-%Y %H:%M"
                    )
                }
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")

# Display generated email
if st.session_state.generated_email:

    result = st.session_state.generated_email

    st.divider()
    st.subheader("Generated Email")

    st.text_input(
        "Email Subject",
        value=result["subject"]
    )

    st.text_area(
        "Email Body",
        value=result["body"],
        height=250
    )

    email_text = (
        f"Subject: {result['subject']}\n\n"
        f"{result['body']}"
    )

    st.download_button(
        "Download Email",
        data=email_text,
        file_name="generated_email.txt",
        mime="text/plain"
    )

# Email history
st.divider()
st.subheader("Email History")

if st.session_state.email_history:

    for email in st.session_state.email_history:

        with st.expander(
            f"{email['subject']} - {email['created_at']}"
        ):
            st.write(email["body"])

else:
    st.info("Your generated emails will appear here.")
