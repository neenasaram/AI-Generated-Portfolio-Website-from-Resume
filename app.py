import streamlit as st
import zipfile
import os
from resume_parser import extract_resume_text
from website_generator import generate_website_files

st.set_page_config(page_title="AI Resume → Portfolio", layout="wide")

st.title("AI-Generated Portfolio Website from Resume")
st.write("Upload your resume and generate a complete portfolio website automatically.")

uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])

if uploaded_file:
    with st.spinner("Extracting resume text..."):
        resume_text = extract_resume_text(uploaded_file)

    st.subheader("Extracted Resume Text")
    st.text_area("Resume Content", resume_text, height=250)

    if st.button("Generate Portfolio Website"):
        with st.spinner("Generating website using AI..."):
            html, css, js = generate_website_files(resume_text)

        st.success("Website Generated Successfully!")

        st.subheader("Website Preview")
        st.components.v1.html(html + f"<style>{css}</style><script>{js}</script>", height=600)

        os.makedirs("output", exist_ok=True)

        with open("output/index.html", "w", encoding="utf-8") as f:
            f.write(html)
        with open("output/style.css", "w", encoding="utf-8") as f:
            f.write(css)
        with open("output/script.js", "w", encoding="utf-8") as f:
            f.write(js)

        zip_path = "portfolio_website.zip"
        with zipfile.ZipFile(zip_path, "w") as zipf:
            zipf.write("output/index.html")
            zipf.write("output/style.css")
            zipf.write("output/script.js")

        with open(zip_path, "rb") as f:
            st.download_button(
                label="Download Website ZIP",
                data=f,
                file_name="portfolio_website.zip",
                mime="application/zip"
            )
