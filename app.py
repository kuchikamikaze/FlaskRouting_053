from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['nm']
        return redirect(url_for('success', name=user))
    return render_template('login.html')   # GET: tampilkan form

@app.route('/success/<name>')
def success(name):
    return 'welcome %s' % name

if __name__ == '__main__':
    app.run(debug=True)