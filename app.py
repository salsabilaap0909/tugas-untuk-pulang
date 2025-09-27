from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", title="Home")

@app.route("/about")
def about():
    return render_template("about.html", title="About Me")

@app.route("/projects")
def myproject():
    return render_template("myproject.html", title="MyProject")

if __name__ == "__main__":
    app.run(debug=True)