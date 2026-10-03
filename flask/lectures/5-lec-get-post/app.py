from flask import Flask, request,render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("search.html")

@app.route('/register')
def form():
    return render_template('register.html')


# @app.route('/register',methods=["POST"])
# def reg():
#     name = request.form.get("name")
#     email = request.form.get("email")

#     return f"Name: {name}, Email: {email}"


# GET-POST Route
# @app.route("/register", methods=["GET", "POST"])
# def register():

#     if request.method == "POST":

#         name = request.form.get("name")
#         email = request.form.get("email")

#         return f"Name: {name}, Email: {email}"

#     return render_template("register.html")

# Basic Validation
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        if not name:
            return "Name is required"

        if not email:
            return "Email is required"

        if not password:
            return "Password is required"

        return "Registration Successful!"

    return render_template("register.html")




#get method
# http://127.0.0.1:5000/search?name=rahul
@app.route("/search")
def search():

    name = request.args.get("name")

    return f"Search Name: {name}"


if __name__ == "__main__":
    app.run(
        debug=True,
        port=8000
    )