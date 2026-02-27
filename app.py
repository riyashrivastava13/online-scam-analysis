import os
from flask import Flask, render_template, request
import matplotlib
matplotlib.use('Agg')   # ← This disables GUI (CRITICAL FIX)
import pandas as pd
import matplotlib.pyplot as plt


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/attacks")
def attacks():
    return render_template("attacks.html")

@app.route("/password", methods=["GET", "POST"])
def password():
    strength = ""
    if request.method == "POST":
        pwd = request.form["password"]
        if len(pwd) < 6:
            strength = "Weak Password"
        elif any(char.isdigit() for char in pwd) and any(char.isupper() for char in pwd):
            strength = "Strong Password"
        else:
            strength = "Medium Password"
    return render_template("password.html", strength=strength)

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/tips")
def tips():
    return render_template("tips.html")


@app.route("/analysis")
def analysis():
    df = pd.read_csv("complaints_small.csv")

    df.columns = df.columns.str.strip()

    if "Product" in df.columns:

        top = df["Product"].value_counts().head(6)

        # SHORTEN names for readability
        top.index = [label[:30] + "..." if len(label) > 30 else label for label in top.index]

        plt.figure(figsize=(10,6))

        # Horizontal bar chart (BEST for long text)
        top.sort_values().plot(kind="barh")

        plt.title("Top Reported Online Scam Categories", fontsize=14)
        plt.xlabel("Number of Complaints")
        plt.ylabel("Fraud Type")

        plt.tight_layout()

        graph_path = os.path.join(app.root_path, "static", "graph.png")
        plt.savefig(graph_path)
        plt.close()

    return render_template("analysis.html")

@app.route("/ai", methods=["GET", "POST"])
def ai():
    result = ""

    if request.method == "POST":
        msg = request.form["message"].lower()

        # Simple AI Knowledge Base (Scam Indicators)
        scam_words = [
            "otp", "urgent", "bank", "verify", "click link",
            "win prize", "lottery", "free money", "account blocked",
            "update kyc", "limited time", "offer expires"
        ]

        score = 0
        for word in scam_words:
            if word in msg:
                score += 1

        # AI Decision Logic
        if score >= 3:
            result = "⚠️ High Risk: This message looks like a SCAM."
        elif score == 2:
            result = "⚠️ Suspicious: Be careful before responding."
        else:
            result = "✅ Looks Safe, but stay alert."

    return render_template("ai_check.html", result=result)    


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)    