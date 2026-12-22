from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "<center><Big> Qs_Flaskapp </big></center> <hr>"
    
@app.route('/bcode')
def bcode():
    return redirect(url_for('bcode.py')
                    
@app.route('/surl')
def surl():
    return redirect(url_for('surl.py')
                    
if __name__ == '__main__':
    app.run(debug=True)
