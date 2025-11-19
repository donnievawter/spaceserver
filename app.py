from flask import Flask, render_template_string, jsonify
import os
import requests
from asgiref.wsgi import WsgiToAsgi
from dotenv import load_dotenv

# Load local .env when present (useful for local runs)
load_dotenv()

NASA_API_KEY = os.getenv("NASA_API_KEY")
NASA_API_URL = os.getenv("NASA_API_URL", "https://api.nasa.gov/planetary/apod")

app = Flask(__name__)

HTML_TEMPLATE = """
<html>
<head>
<style>
   body{
    background-color: black;
    margin: 30px;
   }
   .bp {
     font-size: 2em;
     color: white;
     text-align: center
   }
   img { max-width: 90%; height: auto; display:block; margin: 0 auto }
</style>
</head>
<body>
  <p class='bp'>{{ title }}</p>
  {% if media_url %}
  <p class='bp'><img src='{{ media_url }}' alt='APOD'></p>
  {% endif %}
  <p class='bp'>{{ explanation }}</p>
</body>
</html>
"""


@app.route("/")
def apod_page():
    if not NASA_API_KEY:
        return "NASA_API_KEY not set. Add it to your .env or docker-compose env_file.", 500

    try:
        resp = requests.get(NASA_API_URL, params={"api_key": NASA_API_KEY}, timeout=10)
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:
        return (f"Error fetching NASA APOD: {e}"), 502

    title = data.get("title", "")
    media_url = data.get("url")
    explanation = data.get("explanation", "")

    return render_template_string(HTML_TEMPLATE, title=title, media_url=media_url, explanation=explanation)


@app.route("/api/apod")
def apod_json():
    if not NASA_API_KEY:
        return jsonify({"error": "NASA_API_KEY not set"}), 500

    try:
        resp = requests.get(NASA_API_URL, params={"api_key": NASA_API_KEY}, timeout=10)
        resp.raise_for_status()
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 502


# Wrap Flask (WSGI) app to ASGI so it can be served by Uvicorn
asgi_app = WsgiToAsgi(app)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:asgi_app", host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
