from flask import Flask

app = Flask(__name__)

@app.route('/')
def kansu():
    return '<h1>山田太郎</h1>'

if __name__ == '__main__':
    app.run()