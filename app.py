from flask import Flask,redirect
app=Flask(__name__)
@app.route('/welcome')
def welcome():
    return "Welcome to Home "
@app.route('/bcode')
def bcode():
    return redirect(url_for('/bcode.py')
@app.route('/surl')
def bcode():
    return redirect(url_for('/surl.py')

if __name__ == '__main__':
    app.run(debug=True)
