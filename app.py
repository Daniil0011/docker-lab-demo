import os
from datetime import datetime
from flask import Flask

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "default-app")
LOG_FILE = "/app/logs/app.log"

@app.route("/")
def hello():
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - request received\n")
    return f"Hello from container! APP_NAME={APP_NAME}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)