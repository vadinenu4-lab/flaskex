from flask import Flask,render_template,request
from flask_mysqldb import MySQL
app=Flask(__name__)

app.config['MYSQL_HOST']='localhost'
app.config['MYSQL_USER']='root'
app.config['MYSQL_PASSWORD']=''
app.config['MYSQL_DB']='collage'
mysql=MySQL(app)

@app.route('/')
def index():
    name="nenu"
    age="20"
    city="jamnagar"
    cur=mysql.connection.cursor()
    cur.execute("INSERT INTO mydb(name,age,city) VALUES(%s,%s,%s)",(name,age,city))
    mysql.connection.commit()
    cur.close()
    return "success"

app.run(debug=True)