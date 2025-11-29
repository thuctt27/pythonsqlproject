from flask import Flask,render_template
from pathlib import Path
from db import db

app = Flask(__name__)
# make flask use squlite database with filename provide
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
# this make sure data live in the same current dir as app
app.instance_path = Path(".").resolve()
db.init_app(app)

@app.route("/")
def home():
    return render_template("home.html",my_list=["Thuc","Lisa"])
if __name__ == "__main__":
    app.run(debug=True,port=8888)
