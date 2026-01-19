from flask import Flask, render_template

class Human:
    name = ''
    age = 0

app = Flask(__name__)

@app.route('/')
def index():
    h = Human()
    h.name = '山田太郎'
    h.age = 23

    return render_template('index.html', h=h)

if __name__ == '__main__':
    app.run()