from flask import Flask, render_template
from database import Dababase

app = Flask(__name__)

@app.route('/')
def index():
    db = Dababase()

    products = db.find_all()
    return render_template('findall.html', products=products)

if __name__ == '__main__':
    app.run()