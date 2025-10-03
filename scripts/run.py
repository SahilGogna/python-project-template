import yaml
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Load config
with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

print("🚀 Project:", config.get("project_name"))
print("📂 Input Path:", config.get("input_path"))
print("📂 Output Path:", config.get("output_path"))
print("🔑 API Key (from .env):", os.getenv("API_KEY"))
