from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello world from Flask'

# route using your first name
@app.route('/moises')
def moises():
    return render_template("template.html")

if __name__ == '__main__':
    app.run(debug=True)
