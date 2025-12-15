AI-Generated Portfolio Website from Resume
📌 Overview

This project is an AI-powered application that automatically generates a complete, professional portfolio website using a resume as the only input. Users can upload their resume (PDF or DOCX), and the system converts it into a fully functional portfolio website with structured sections and downloadable website files.

The project demonstrates an end-to-end AI pipeline combining resume parsing, prompt engineering, LLM-based code generation, and cloud deployment.

🚀 Features

Upload resume in PDF or DOCX format

Automatic extraction of resume content

Multi-stage LLM pipeline for:

Structured data generation

Website code generation

Generates:

index.html

style.css

script.js

Live website preview inside the app

Downloadable ZIP file for deployment

Secure API key handling using environment variables / Hugging Face Secrets

🧠 System Architecture

Resume Upload (Streamlit UI)

Resume Text Extraction (PyPDF2 / python-docx)

LLM #1: Resume → Structured Website Specification

LLM #2: Structured Data → HTML/CSS/JS Code

Website Preview

ZIP File Export

🛠️ Tech Stack
Category	Tools
Frontend	Streamlit
Backend	Python
Resume Parsing	PyPDF2, python-docx
LLM Integration	OpenAI API
Deployment	Hugging Face Spaces
Packaging	zipfile
