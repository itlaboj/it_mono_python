from flask import Flask, render_template, request
from database import Dababase

app = Flask(__name__)

@app.route('/')
def list():
    db = Dababase()

    diaries = db.find_all()
    return render_template('list.html', diaries=diaries)

if __name__ == '__main__':
    app.run()