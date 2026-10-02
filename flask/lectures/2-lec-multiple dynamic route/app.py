from flask import Flask , request

app = Flask(__name__)


@app.route("/")
def home():
    return "Home Page"


@app.route("/about")
def about():
    return "About Page"


@app.route("/contact")
def contact():
    return "Contact Page"


#parameter
@app.route("/student/<int:id>/<string:name>")
def student(id,name):
    return f"Student ID: {id} Name :- {name}"


#query Parameter
@app.route('/search')
def search():
    # If the URL is: /search?keyword=python&limit=10
    keyword = request.args.get('keyword')
    limit = request.args.get('limit')
    
    return f"Search keyword: {keyword}, Limit: {limit}"


if __name__ == "__main__":
    app.run(
        debug=True,
        port=8000
    )