# Python Project Template

A lightweight template for local Python projects.

## 🚀 Setup

```bash
git clone <your-repo-url>
cd python-project-template

# Create virtual environment
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## ⚙️ Config

- Copy `.env.example` → `.env` and fill values.
- Update `config.yaml` for project paths.

⚠️ **Important: Do NOT commit your `.env` file** — it can contain secrets (API keys, DB URLs).  
`.env.example` is only a template to show structure. Keep your real `.env` local.

## 📁 Data Folder

- Anything in `data/` is ignored by Git (except `data/.gitkeep` so the folder exists in the repo).
- Place your local datasets in `data/`.

## ▶️ Run

```bash
python scripts/run.py
```

This will load configs and environment variables.
