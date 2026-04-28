from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Hello from Google App Engine!</h1><p>Deployed by Sara</p>'

if __name__ == '__main__':
    app.run()