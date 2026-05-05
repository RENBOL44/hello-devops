from flask import Flask
app = flask(__name__)

@app.route('/')
def hello():
    return "olá,devops, Uni Cet"

    if__name__=='__main__':
        app.run(host='0.0.0.0',port=10000)
        