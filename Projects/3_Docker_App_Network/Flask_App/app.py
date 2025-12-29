from flask import Flask
import pymysql

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask!"

@app.route('/insert_data')
def insert_data():
    connection = pymysql.connect(
        host='mysql_container',
        user='root',
        password='rootpassword',
        database='mydatabase'
    )
    #Create a cursor object using the connection
    cursor = connection.cursor()

    #Insert data into the database
    insert_query = "INSERT INTO users (username, email) VALUES (%s, %s)"
    data = ('hari', 'abc@gmail.com')
    cursor.execute(insert_query, data)

    #Commit the transaction
    connection.commit()
    cursor.close()
    connection.close()

    return "Data inserted successfully!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000,debug=True)