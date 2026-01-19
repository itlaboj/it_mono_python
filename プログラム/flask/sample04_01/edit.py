from flask import Flask, render_template
from database import Dababase

app = Flask(__name__)

@app.route('/')
def index():
    db = Dababase()

    result = db.edit('006', 'ピーチ', 400)
    return render_template('edit.html', result=result)

if __name__ == '__main__':
    app.run()