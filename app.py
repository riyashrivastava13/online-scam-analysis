from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import os
from flask import Flask, render_template, request
import matplotlib
matplotlib.use('Agg')   # ← This disables GUI (CRITICAL FIX)
import pandas as pd
import matplotlib.pyplot as plt


app = Flask(__name__)

# ---------------- MACHINE LEARNING MODEL ----------------

messages = [
    # Scam
    "Win money now",
    "Click this link",
    "Your OTP is 1234",
    "Urgent verify account",
    "You won a lottery",
    "Free money offer",
    "Limited time offer click now",
    "Update your bank details",
    "Your account is blocked",
    "Verify your KYC immediately",
    "Send OTP to continue",
    "Claim your prize now",
    "Congratulations you won cash",
    "Click here to claim reward",
    "Urgent action required",
    "Account suspended verify now",
    "You have won iphone",
    "Bank alert verify details",
    "Lottery winner contact now",
    "Get instant loan approval",

    # Safe
    "Hello friend",
    "Meeting tomorrow",
    "Happy birthday",
    "Let's go for lunch",
    "Call me when free",
    "See you in class",
    "Good morning",
    "How are you doing",
    "Project submission tomorrow",
    "Let's study together",
    "Dinner plan tonight",
    "Can you send notes",
    "Where are you",
    "See you soon",
    "All the best for exam",
    "Thanks for help",
    "Good night",
    "Let's meet in library",
    "Assignment completed",
    "Join the meeting at 5"
]

labels = [
    1,1,1,1,1,1,1,1,1,1,
    1,1,1,1,1,1,1,1,1,1,

    0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = LogisticRegression()
model.fit(X, labels)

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
        user_input = request.form["message"]

        input_data = vectorizer.transform([user_input])
        prediction = model.predict(input_data)

        if prediction[0] == 1:
            result = "⚠️ Scam Detected!"
        else:
            result = "✅ Safe Message"

    return render_template("ai_check.html", result=result) 

  
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)      