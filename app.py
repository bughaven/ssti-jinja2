from flask import Flask, render_template, request, render_template_string
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "6c83327e70ad90e00e8b3cd748259278041663a931b3ab4a1d9d4debae73be8c0d11fe81e91780f50d8f507b42e40f5892cf3a868c71d3f1bd7dc2a1e4baa8f0"

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/preview", methods=["POST"])
def preview():
    name = request.form.get("name", "Candidate")
    email = request.form.get("email", "candidate@example.com")
    today = datetime.now().strftime("%B %d, %Y")

    # Vulnerable: user input langsung di-embed ke template
    letter = f"""
    <p>{today}</p>

    <p>Subject: Official Offer of Employment</p>

    <p>Dear {name},</p>

    <p>
    We are pleased to extend to you this formal offer of employment with
    <strong>Example Corporation</strong>. After reviewing your profile and considering your
    qualifications, we are confident that your expertise and dedication will make a
    significant contribution to our team.
    </p>

    <p>
    As part of our onboarding process, we have registered your contact email as:
    <strong>{email}</strong>. This address will be used for all further official communications,
    including the sending of your employment contract, company policies, and training schedule.
    </p>

    <p>
    Please review the terms and conditions that will be sent to you separately, and confirm
    your acceptance within the next five (5) business days. We look forward to working with you
    and achieving great success together.
    </p>

    <p>Sincerely,<br>
    Human Resources Department<br>
    Example Corporation</p>
    """
    return render_template_string(letter)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8030, debug=True)
