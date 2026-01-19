from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/other', methods=['GET'])
def other():
    if request.method == 'GET':
        data = request.args.get('data')

    return render_template('other.html', data=data)

if __name__ == '__main__':
    app.run()