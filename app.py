from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    """Render the resume page directly from index.html."""
    return render_template("index.html", title="John Doe — Resume")
