import os

from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    message = os.getenv("APP_MESSAGE", "Hello from Azure App Service!")
    return f"""
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Python on Azure App Service</title>
      </head>
      <body>
        <h1>{message}</h1>
        <p>This Flask application is running on Azure App Service.</p>
      </body>
    </html>
    """


@app.get("/health")
def health():
    return {"status": "healthy"}, 200
