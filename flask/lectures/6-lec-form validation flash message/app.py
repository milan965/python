from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import flash


app = Flask(__name__)

app.secret_key = "my-secret-key"


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")


        # Validation

        if not name:
            flash("Name is required!", "danger")

            return redirect(url_for("/"))


        if not email:
            flash("Email is required!", "danger")

            return redirect(url_for("/"))


        if not password:
            flash("Password is required!", "danger")

            return redirect(url_for("/"))


        # Success

        flash(
            "Registration successful!",
            "success"
        )

        return redirect(url_for("login"))


    return render_template("register.html")


@app.route("/login")
def login():

    return "Login Page"


if __name__ == "__main__":
    app.run(
        debug=True,
        port=8000
    )