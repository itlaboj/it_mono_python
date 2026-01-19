from flask import Flask, render_template
from database import Dababase

app = Flask(__name__)

@app.route('/')
def index():
    db = Dababase()

    result = db.regist('006', 'もも', 350)
    return render_template('regist.html', result=result)

if __name__ == '__main__':
    app.run()