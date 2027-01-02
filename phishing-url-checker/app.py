import streamlit as st
from url_checker import check_url

st.set_page_config(
    page_title="Phishing URL Awareness Checker",
    page_icon="🔎",
    layout="centered"
)

st.title("🔎 Phishing URL Awareness Checker")

st.write(
    "Enter a website URL to check for common suspicious signs."
)

url = st.text_input(
    "Website URL",
    placeholder="example.com"
)

if st.button("Check URL"):
    if not url.strip():
        st.warning("Please enter a URL.")
    else:
        result = check_url(url)

        st.subheader("Analysis Result")

        st.metric("Risk Score", result["score"])

        if result["risk"] == "High":
            st.error("High Risk")
        elif result["risk"] == "Medium":
            st.warning("Medium Risk")
        elif result["risk"] == "Low":
            st.success("Low Risk")
        else:
            st.info("Invalid URL")

        st.write("**Findings:**")

        for finding in result["findings"]:
            st.write("•", finding)

st.divider()

st.caption(
    "Educational project only. A low-risk result does not guarantee "
    "that a website is genuine or safe."
)