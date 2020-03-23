from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello World, aml_app.py!"

@app.route("/test")
def test():
    return "test!"

if __name__ == '__main__':
    app.run()