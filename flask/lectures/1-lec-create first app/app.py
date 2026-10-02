# Flask import
from flask import Flask

#Create flask application
app = Flask(__name__)

#create route
@app.get('/')
def home():
    return "Har Har Mahadev"

if __name__ == "__main__":
    app.run(
        debug=True,
        port=8000
    )


#run app :- python app.py
# Running on http://127.0.0.1:8000