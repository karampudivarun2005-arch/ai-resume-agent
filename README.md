# AI Resume Agent

A static, rule-based resume analysis tool for career preparation.

## How It Works

This application performs **local, client-side rule-based analysis** of your resume against a job description. It does **not** use AI/ML models or call external APIs. The analysis works by:

1. **Skill Extraction**: Scanning the job description for known skills from a predefined list (Python, Java, React, AWS, Docker, etc.)
2. **Keyword Matching**: Checking whether each required skill appears in your resume text using pattern matching
3. **Score Calculation**: Computing an estimated match percentage based on the ratio of matched to required skills
4. **Recommendations**: Generating actionable tips for improving your resume based on missing skills

The analysis is entirely rule-based — there is no machine learning, no natural language processing, and no external service calls.

## Features

- Upload or paste your resume (supports PDF, DOCX, and TXT formats)
- Paste a job description to analyze
- Get an estimated skill match score
- View matched and missing skills
- Receive personalized recommendations
- Generate interview questions based on required skills
- Download your analysis report
- Chat with a career assistant about your results

## Deployment

This is a **static web application** and can be deployed to any static hosting service.

### Deploy to Netlify

1. Go to [Netlify](https://www.netlify.com/) and sign in
2. Click "New site from Git"
3. Connect your GitHub repository
4. Set the publish directory to the repository root (or leave it empty)
5. Click "Deploy site"

Alternatively, you can drag and drop the `index.html` file directly to Netlify's drag-and-drop deploy area.

### Local Development

Simply open `index.html` in a web browser. No server or build step is required.

## Project Structure

- `index.html` — The complete static application (HTML, CSS, and JavaScript)
- `app.py` — Flask backend (optional, not required for static deployment)
- `requirements.txt` — Python dependencies for the Flask backend

## Author

Developed by Varun Karampudi
