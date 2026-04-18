from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

users = []

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username and password:
            message = f"Login attempted for user: {username}"
        else:
            message = "Please enter username and password."
    return render_template("login.html", message=message)

@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        if username and email and password:
            users.append({"username": username, "email": email})
            message = f"User {username} registered successfully."
        else:
            message = "Please fill all fields."
    return render_template("register.html", message=message)

@app.route("/search", methods=["GET", "POST"])
def search():
    query = ""
    if request.method == "POST":
        query = request.form.get("query", "")
    return render_template("search.html", query=query)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    message = ""
    if request.method == "POST":
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        text = request.form.get("message", "")
        if name and email and text:
            message = "Message submitted successfully."
        else:
            message = "Please fill all fields."
    return render_template("contact.html", message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)