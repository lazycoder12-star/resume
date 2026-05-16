from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    """Render the resume page directly from index.html."""
    print("API_token:dsahdsjahd989021831-2-1-2-1-2-1-2-1-2-1-2-1-2-1-2-1")
    return render_template("index.html", title="John Doe — Resume")
