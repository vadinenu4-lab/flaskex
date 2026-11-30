from flask import Flask,request
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/collage'
app.config['SQLALCHEMY_MODIFICATIONS']=False
db= SQLAlchemy(app)

class mydb(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=False,nullable=False)
    age = db.Column(db.Integer, )
    city = db.Column(db.String(120), unique=False,nullable=False)

@app.route('/')
def index():
    name="nancy"
    age="21"
    city="jamnagar"
    entry=mydb(name=name,age=age,city=city)
    db.session.add(entry)
    db.session.commit()
    return "success"
app.run(debug=True)