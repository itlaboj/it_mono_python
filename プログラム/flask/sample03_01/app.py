from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/other', methods=['GET'])
def other():
    return render_template('other.html')

if __name__ == '__main__':
    app.run()