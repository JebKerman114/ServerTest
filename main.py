import flask
app = flask.Flask(__name__)
@app.route('/')
def root_main():
    return '康神开播啦？'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)