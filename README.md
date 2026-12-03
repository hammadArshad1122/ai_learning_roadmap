# AI Learning Roadmap Generator

An AI-powered Streamlit application that creates personalized learning roadmaps
using the Groq API.

## Features

- Learning domain input
- Beginner, Intermediate, and Advanced skill levels
- Learning duration and weekly study-hour settings
- Optional learning goal
- AI-generated phases, topics, exercises, projects, and milestones
- Download roadmap as a Markdown file

## Files

- `app.py` — Streamlit application
- `requirements.txt` — Python dependencies

## Run locally

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set your Groq API key as an environment variable.

   **Windows PowerShell:**

   ```powershell
   $env:GROQ_API_KEY="your_groq_api_key"
   ```

   **macOS/Linux:**

   ```bash
   export GROQ_API_KEY="your_groq_api_key"
   ```

5. Run the app:

   ```bash
   streamlit run app.py
   ```

## Configure the Groq model

The default model ID in `app.py` is `llama-3.3-70b-versatile`.
If that model is unavailable in your Groq account, set `GROQ_MODEL` to a
currently supported model ID from the Groq Console.

## Deploy on Streamlit Community Cloud

1. Upload `app.py` and `requirements.txt` to a GitHub repository.
2. Create an app in Streamlit Community Cloud and select `app.py`.
3. Open the app's **Settings / Secrets** section.
4. Add:

   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   ```

5. Save and deploy.

Never commit your API key to GitHub or place it directly in source code.

## Development note

Google Colab can be used to write and test the Python code. Streamlit Community
Cloud (or another hosting provider) runs the deployed web application; a Colab
runtime is not a permanent web server.
