
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="NexaMind AI",
    page_icon="🧠",
    layout="wide"
)

# Session state
defaults = {
    "token": None,
    "user": None,
    "messages": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# API connection
def api_request(method, endpoint, **kwargs):
    headers = {}

    if st.session_state.token:
        headers["Authorization"] = (
            f"Bearer {st.session_state.token}"
        )

    try:
        return requests.request(
            method,
            f"{API_URL}{endpoint}",
            headers=headers,
            timeout=180,
            **kwargs
        )

    except requests.exceptions.RequestException:
        st.error(
            "Cannot connect to the backend or request timed out."
        )
        return None


# Display API errors
def show_error(response):
    try:
        st.error(response.json().get(
            "detail", "Request failed."
        ))
    except ValueError:
        st.error(f"Request failed: {response.status_code}")


# Login and registration
def authentication_page():

    st.title("🧠 NexaMind AI")
    st.subheader("Intelligent Enterprise Knowledge Assistant")

    st.caption(
        "Powered by LLMs, RAG and Agentic AI"
    )

    st.divider()

    login_tab, register_tab = st.tabs(
        ["Login", "Register"]
    )

    with login_tab:

        with st.form("login_form"):

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Login",
                use_container_width=True
            )

        if submitted:

            if not username or not password:
                st.warning("Enter username and password.")

            else:
                response = api_request(
                    "POST",
                    "/login",
                    json={
                        "username": username,
                        "password": password
                    }
                )

                if response is not None:

                    if response.status_code == 200:

                        data = response.json()

                        st.session_state.token = data[
                            "access_token"
                        ]

                        st.session_state.user = data["user"]
                        st.session_state.messages = []

                        st.rerun()

                    else:
                        show_error(response)

    with register_tab:

        with st.form("register_form"):

            new_username = st.text_input(
                "Create username"
            )

            email = st.text_input("Email address")

            new_password = st.text_input(
                "Create password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm password",
                type="password"
            )

            registered = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

        if registered:

            if not all([
                new_username,
                email,
                new_password,
                confirm_password
            ]):
                st.warning("Complete all fields.")

            elif new_password != confirm_password:
                st.error("Passwords do not match.")

            elif len(new_password) < 12:
                st.warning(
                    "Use at least 12 characters."
                )

            else:
                response = api_request(
                    "POST",
                    "/register",
                    json={
                        "username": new_username,
                        "email": email,
                        "password": new_password
                    }
                )

                if response is not None:

                    if response.status_code in [200, 201]:
                        st.success(
                            "Registration successful. "
                            "Please log in."
                        )

                    else:
                        show_error(response)


# Chat interface
def chat_page():

    st.title("💬 NexaMind AI Assistant")

    st.caption(
        "Ask questions about your enterprise documents."
    )

    if not st.session_state.messages:

        st.info(
            "Welcome! Ask me about HR policies, "
            "employee benefits or travel policies."
        )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("intent"):
                st.caption(
                    f"Agent: {message['intent'].title()}"
                )

            if message.get("sources"):

                with st.expander("Source Documents"):

                    for source in message["sources"]:
                        st.write(source)

    question = st.chat_input(
        "Ask NexaMind AI anything..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("NexaMind AI is thinking..."):

                response = api_request(
                    "POST",
                    "/chat",
                    json={"question": question}
                )

            if response is not None:

                if response.status_code == 200:

                    data = response.json()

                    answer = data["answer"]
                    sources = data.get("sources", [])
                    intent = data.get("intent", "")

                    st.markdown(answer)

                    st.caption(
                        f"Agent: {intent.title()}"
                    )

                    if sources:

                        with st.expander("Source Documents"):

                            for source in sources:
                                st.write(source)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources,
                        "intent": intent
                    })

                else:
                    show_error(response)


# Admin dashboard
def admin_page():

    st.title("📊 Admin Dashboard")

    response = api_request(
        "GET",
        "/admin/dashboard"
    )

    if response is None:
        return

    if response.status_code != 200:
        show_error(response)
        return

    st.success("Welcome to the Admin Dashboard")

    st.subheader("Upload Knowledge Documents")

    uploaded_file = st.file_uploader(
        "Choose a document",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file is not None:

        st.write("File:", uploaded_file.name)

        st.write(
            "Size:",
            round(uploaded_file.size / 1024, 2),
            "KB"
        )

        if st.button(
            "Upload and Index Document",
            use_container_width=True
        ):

            with st.spinner(
                "Processing and indexing document..."
            ):

                response = api_request(
                    "POST",
                    "/admin/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type
                        )
                    }
                )

            if response is not None:

                if response.status_code == 200:

                    data = response.json()

                    st.success(
                        "Document uploaded successfully!"
                    )

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Chunks Created",
                        data.get("chunks_created", 0)
                    )

                    col2.metric(
                        "Status",
                        "Indexed"
                    )

                    st.json(data)

                else:
                    show_error(response)


# Main application
def main():

    if not st.session_state.token:
        authentication_page()
        return

    user = st.session_state.user

    with st.sidebar:

        st.title("🧠 NexaMind AI")

        st.divider()

        st.write(
            f"Welcome, **{user['username']}**"
        )

        st.caption(
            f"Role: {user['role'].title()}"
        )

        st.divider()

        pages = ["AI Assistant"]

        if user["role"] == "admin":
            pages.append("Admin Dashboard")

        page = st.radio("Navigation", pages)

        st.divider()

        if st.button(
            "🗑️ Clear Chat",
            use_container_width=True
        ):

            response = api_request(
                "POST",
                "/chat/clear"
            )

            if response is not None:

                if response.status_code == 200:

                    st.session_state.messages = []
                    st.rerun()

                else:
                    show_error(response)

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.clear()
            st.rerun()

        st.divider()

        st.caption("NexaMind AI | Version 1.0")

    if page == "AI Assistant":
        chat_page()

    elif page == "Admin Dashboard":
        admin_page()


if __name__ == "__main__":
    main()
