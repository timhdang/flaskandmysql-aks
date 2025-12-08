import time
from flask import Flask, render_template, jsonify
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()
required_vars = ['MYSQL_HOST', 'MYSQL_USER', 'MYSQL_PASSWORD', 'MYSQL_DATABASE']
for var in required_vars:
    if var not in os.environ:
        print(f"Missing env variable: {var}")
        sys.exit(1)

db_config = {
    'host': os.environ['MYSQL_HOST'],      # Host of the MySQL server
    'user': os.environ['MYSQL_USER'],      # MySQL username
    'password': os.environ['MYSQL_PASSWORD'],  # MySQL password
    'database': os.environ['MYSQL_DATABASE'],  # MySQL database name
    'port': 3306
}

print(db_config)
if not all(db_config.values()):
    raise ValueError("Missing required environment variables")
app = Flask(__name__)
time.sleep(25)
connection = mysql.connector.connect(**db_config)
print("Connected successfully!")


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