from flask import Flask, jsonify, request, render_template
import mysql.connector

app = Flask(__name__)

# Configuración de la base de datos (XAMPP)
db_config = {
    'host': 'localhost',  # Servidor de XAMPP
    'user': 'root',       # Usuario por defecto de XAMPP
    'password': '',       # Contraseña por defecto de XAMPP (vacía)
    'database': 'queue_management'  # Nombre de la base de datos
}

# Función para obtener la conexión a la base de datos
def get_db_connection():
    return mysql.connector.connect(**db_config)

# Ruta principal para jalar el frontend
@app.route('/')
def index():
    return render_template('index.html')

# Ruta para agregar un usuario
@app.route('/add-user', methods=['POST'])
def add_user():
    data = request.get_json()
    name = data.get('name')

    if not name:
        return jsonify({'error': 'El nombre es requerido'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # Verificar cuántos usuarios hay en la cola
        cursor.execute("SELECT COUNT(*) FROM users WHERE type = 'queue'")
        queue_count = cursor.fetchone()[0]

        if queue_count < 10:
            # Agregar a la cola
            cursor.execute(
                "INSERT INTO users (name, position, type) VALUES (%s, %s, 'queue')",
                (name, queue_count + 1)
            )
            conn.commit()
            return jsonify({'message': f'Usuario {name} agregado a la cola. Posición: {queue_count + 1}'})
        else:
            # Agregar a la lista de espera
            cursor.execute("SELECT COUNT(*) FROM users WHERE type = 'waitlist'")
            waitlist_count = cursor.fetchone()[0]
            cursor.execute(
                "INSERT INTO users (name, position, type) VALUES (%s, %s, 'waitlist')",
                (name, waitlist_count + 1)
            )
            conn.commit()
            return jsonify({'message': f'La cola está llena. Usuario {name} agregado a la lista de espera. Posición: {waitlist_count + 1}'})
    finally:
        cursor.close()
        conn.close()

# Ruta para eliminar un usuario
@app.route('/remove-user', methods=['POST'])
def remove_user():
    data = request.get_json()
    name = data.get('name')

    if not name:
        return jsonify({'error': 'El nombre es requerido'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # Eliminar el usuario de la cola
        cursor.execute("DELETE FROM users WHERE name = %s AND type = 'queue'", (name,))
        conn.commit()

        # Mover el primer usuario de la lista de espera a la cola
        cursor.execute("SELECT * FROM users WHERE type = 'waitlist' ORDER BY position LIMIT 1")
        next_user = cursor.fetchone()

        if next_user:
            cursor.execute(
                "UPDATE users SET type = 'queue', position = (SELECT COUNT(*) FROM users WHERE type = 'queue') + 1 WHERE id = %s",
                (next_user[0],)
            )
            conn.commit()

        return jsonify({'message': f'Usuario {name} eliminado de la cola.'})
    finally:
        cursor.close()
        conn.close()

# Ruta para obtener el estado actual
@app.route('/status', methods=['GET'])
def get_status():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT name, position FROM users WHERE type = 'queue' ORDER BY position")
        queue = cursor.fetchall()

        cursor.execute("SELECT name, position FROM users WHERE type = 'waitlist' ORDER BY position")
        waitlist = cursor.fetchall()

        return jsonify({'queue': queue, 'waitlist': waitlist})
    finally:
        cursor.close()
        conn.close()

@app.route('/clear-queue', methods=['POST'])
def clear_queue():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM users WHERE type = 'queue'")
        conn.commit()
        return jsonify({'message': 'Cola eliminada correctamente.'})
    finally:
        cursor.close()
        conn.close()

@app.route('/clear-waitlist', methods=['POST'])
def clear_waitlist():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM users WHERE type = 'waitlist'")
        conn.commit()
        return jsonify({'message': 'Lista de espera eliminada correctamente.'})
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    app.run(debug=True)