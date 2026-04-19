from flask import Flask, render_template, request, redirect, url_for
import mysql.connector 
import webview

app = Flask(__name__, template_folder = 'templates')

DB_CONFIG = {
    'host':'127.0.0.1',
    'user':'root',
    'password':'admin',
    'database':'db_app',
    'port':3306 
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def index():
        cnx = get_db_connection()
        cursor = cnx.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, nombre, correo, puesto FROM usuarios ORDER BY id DESC"
        )

        users = cursor.fetchall() 

        cursor.close()
        cnx.close()

        return render_template('index.html', users = users ) 

@app.route('/add', methods = ['GET','POST']) 
def add_user(): 

        if request.method == 'POST':
            nombre = request.form['nombre']
            correo = request.form['correo']
            puesto = request.form['puesto']
            
            cnx = get_db_connection()
            cursor = cnx.cursor()
            cursor.execute(
                "INSERT INTO usuarios (nombre, correo, puesto) VALUES (%s, %s, %s)", (nombre, correo, puesto)
            )

            cnx.commit()
            cursor.close()
            cnx.close()
            return redirect(url_for('index')) 
        
        return render_template('add_user.html')

@app.route('/edit/<int:id>', methods = ['GET','POST'])
def edit_user(id):
        cnx = get_db_connection()
        cursor = cnx.cursor(dictionary=True) 

        if request.method == 'POST':
            nombre = request.form['nombre']
            correo = request.form['correo']
            puesto = request.form['puesto']

            cursor.execute(
                "UPDATE usuarios SET nombre=%s, correo=%s, puesto=%s WHERE id=%s", (nombre, correo, puesto, id) 
            ) 

            cnx.commit()
            cnx.close()
            cnx.close()
            return redirect(url_for('index'))
        
        cursor.execute("SELECT * FROM usuarios WHERE id = %s", (id,))
        user = cursor.fetchone()
        cursor.close()
        cnx.close()
        
        return render_template('edit_user.html', user = user) 

@app.route('/delete/<int:id>', methods=['POST'])
def delete_user(id):
        
        cnx = get_db_connection()
        cursor = cnx.cursor()
        cursor.execute(
            "DELETE FROM usuarios WHERE id=%s", (id,) 
        )

        cnx.commit()
        cursor.close()
        cnx.close()
        return redirect(url_for('index')) 

if __name__ == '__main__':
    webview.create_window('Usuarios - App de escritorio', app, width=900, height=600)
    webview.start() 
