# AI Chat Stream (FastAPI + Gemini)

A lightweight, streaming AI chat interface built with **FastAPI**, **LangChain**, and **Google Gemini**. It features a pure HTML/JS frontend served directly by the backend for a simple, monolithic deployment.

## 🛠 Prerequisites

This project uses **Mise** to manage tools and **UV** for ultra-fast Python package management.

- **OS:** macOS or Linux
- **Tools:** [Mise](https://mise.jdx.dev/) (installed and active in your shell)

## 🚀 Local Development Setup

### 1. Clone & Install Tools

Mise will automatically install the correct version of Python and UV when you enter the directory.

```bash
git clone this-repo-url
cd ai-practice
mise install
```

### 2. Install Dependencies

Use `uv` to create the virtual environment and install all libraries.

```bash
uv sync
```

### 3. Configure Environment Variables

We use `python-dotenv` to manage secrets. Never commit your real API keys.

- Copy the example file:

```bash
cp .env.example .env
```

- Open `.env` and paste your Google API Key:

```bash
GOOGLE_API_KEY=AIzaSy...
```

### 4. Run the Dev Server

We use **Poe** (task runner) to start the server with hot-reloading.

```bash
poe dev
```

- Frontend: Open http://localhost:8000 in your browser.

- API Docs: Available at http://localhost:8000/docs.

## 📦 Managing Dependencies

If you add new libraries (e.g., `uv add pandas`), you must update the requirements.txt file before deploying, as Railway relies on it.

We have a custom task for this:

```bash
# 1. Add your library
uv add <library_name>

# 2. Update requirements.txt
poe export
```

## ☁️ Deployment (Railway)

This project is configured for seamless deployment on Railway.

- Preparation
  Ensure you have committed the latest configuration files:

      -  Procfile (Tells Railway how to start the app)

      - requirements.txt (Generated via poe export)

- Deploy

  - Log in to Railway and create a New - Project → Deploy from GitHub Repo.

  - Select this repository.

  - The build might fail initially (or the app will crash) because the API key is missing.

- Configure Secrets

  - Go to your project dashboard in Railway.

  - Click the Variables tab.

  - Add the following variable name: `GOOGLE_API_KEY` the value being your actual API key starting with AIza...
  - Railway will automatically redeploy.

- Go Live

  - Go to the Settings tab.

  - Under Networking, click Generate Domain.

  - Visit your new public URL!
