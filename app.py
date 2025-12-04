from flask import Flask, render_template, jsonify
import mysql.connector
import os

db_config = {
    'user': os.getenv('MYSQL_USER'),
    'password': os.getenv('MYSQL_PASSWORD'),
    'host': os.getenv('MYSQL_HOST'),
    'database': os.getenv('MYSQL_DATABASE'),
}

if not all(db_config.values()):
    raise ValueError("Missing required environment variables")
app = Flask(__name__)

connection = mysql.connector.connect(**db_config)


# Function to get the current counter value
def get_counter_value():
    #connection = mysql.connector.connect(**db_config)
    cursor = connection.cursor()
    cursor.execute("SELECT value FROM counter_db WHERE id = 1")
    value = cursor.fetchone()[0]
    print("counter =", value)
    cursor.close()
   
    return value

# Function to update the counter value
def update_counter_value(new_value):
    cursor = connection.cursor()
    cursor.execute("UPDATE counter_db SET value = %s WHERE id = 1", (new_value,))
    connection.commit()
    cursor.close()
    

@app.route('/')
def index():
    counter = get_counter_value()
    return render_template('index.html', counter=counter)

@app.route('/up', methods=['POST'])
def up():
    counter = get_counter_value()
    update_counter_value(counter + 1)
    return jsonify({"count": counter})

@app.route('/down', methods=['POST'])
def down():
    counter = get_counter_value()
    update_counter_value(counter - 1)
    return jsonify({"count": counter})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)