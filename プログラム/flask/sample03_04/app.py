from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/other', methods=['POST'])
def other():
    if request.method == 'POST':
        name = request.form.get('name')

    return render_template('other.html', name=name)

if __name__ == '__main__':
    app.run()