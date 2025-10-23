from flask import Flask, render_template 
import sqlite3
app=Flask(__name__)
# conexcion a la base de datos
def get_db_connection():
    conn=sqlite3. connect('database.db')
    conn.row_factory=sqlite3.Row
    return conn
#rota principal que muestra los datos de la tabla fke
@app.route('/')
def index():
    conn=get_db_connection()
    rows=conn.execute('select*from fake').fetchall()
    conn.close()
    return render_template('index.html',rows=rows)
if __name__=='__main__':
    app.run(debug=True)