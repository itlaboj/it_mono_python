from flask import Flask, render_template
from database import Dababase

app = Flask(__name__)

@app.route('/')
def index():
    db = Dababase()

    product = db.find('002')
    return render_template('find.html', product=product)

if __name__ == '__main__':
    app.run()