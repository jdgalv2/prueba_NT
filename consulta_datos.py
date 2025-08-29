import mysql.connector
import csv

try:
    mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345",
    database="db"
    )
    mycursor = mydb.cursor()

    val = ("2019-05-03","MiPasajefy")
    query = "select sum(amount) from charges where paid_at = %s and company_name = %s "
    mycursor.execute(query,val)
    result = mycursor.fetchall()
    print("Monto total:")
    print(result)
    mydb.close()



except Exception as e:
    print("Error al conectarse a la base de datos")
    print(e) 
    