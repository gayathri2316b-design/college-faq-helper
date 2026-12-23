from flask import Flask

app = Flask(__name__)
@app.route("/")
def home():
    return "<center><h1>College FAQ Helper</h1><br><p>It works!</p></center>"

@app.route("/about")
def about():
    return "<p>Build by GAYATHRI</p>"

if __name__=='__main__':
    app.run(debug=True)
    