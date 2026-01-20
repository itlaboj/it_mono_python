from flask import Flask, render_template, request
from database import Dababase

app = Flask(__name__)

@app.route('/')
def list():
    db = Dababase()

    diaries = db.find_all()
    return render_template('list.html', diaries=diaries)

@app.route('/regist', methods=['GET', 'POST'])
def regist():
    if request.method == 'POST':
        date = request.form.get('date')
        content = request.form.get('content')
        
        db = Dababase()
        result = db.regist(date, content)

        return list()

    return render_template('regist.html')

@app.route('/edit', methods=['GET', 'POST'])
def edit():
    db = Dababase()
    
    if request.method == 'POST':
        no = request.form.get('no')
        date = request.form.get('date')
        content = request.form.get('content')
        
        result = db.edit(no, date, content)

        return list()

    no = request.args.get('no')
    diary = db.find(no)

    return render_template('edit.html', diary=diary)

@app.route('/delete', methods=['GET', 'POST'])
def delete():
    db = Dababase()
    
    if request.method == 'POST':
        no = request.form.get('no')      
        result = db.delete(no)

        return list()
        
    no = request.args.get('no')
    diary = db.find(no)

    return render_template('delete.html', diary=diary)

if __name__ == '__main__':
    app.run()