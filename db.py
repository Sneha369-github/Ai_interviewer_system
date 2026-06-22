import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",
    database="ai_interviewer"
)

cursor = connection.cursor()