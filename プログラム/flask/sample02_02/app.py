from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    name = '山田太郎'
    ary = [10, 20, 30]
    dic = {'id': 10, 'name': '佐藤花子'}

    return render_template('index.html', name=name, age=23, ary=ary, dic=dic)

if __name__ == '__main__':
    app.run()