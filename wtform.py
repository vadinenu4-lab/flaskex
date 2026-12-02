from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, validators
from wtforms import ValidationError

app = Flask(__name__)
app.secret_key = 'development_key'

class Contactform(FlaskForm):
    name=StringField("your name",[validators.DataRequired("please enter your name")])
    submit = SubmitField("submit")

@app.route('/')
def contact():
    form=Contactform()
    return render_template('wtform.html',form=form)

@app.route('/info',methods=['POST'])
def info():
    form=Contactform()
    if request.method=='POST':
        if form.validate():
            name= form.name.data
            return name

    return render_template('wtform.html',form=form)

app.run(debug=True)