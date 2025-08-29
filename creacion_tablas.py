
import mysql.connector
import csv

print("Inicio")
try:
    mydb = mysql.connector.connect(
      host="localhost",
      user="root",
      password="12345",
      database="db"
    )
    mycursor = mydb.cursor()
    mycursor.execute("CREATE TABLE IF NOT EXISTS data_prueba (" \
         "id VARCHAR(40) NOT NULL," \
         "company_name  VARCHAR(130)," \
         "company_id VARCHAR(40)," \
         "amount DECIMAL(20,2)," \
         "status VARCHAR(30)," \
         "created_at TIMESTAMP," \
         "paid_at TIMESTAMP )")
    
    mycursor.execute("CREATE TABLE IF NOT EXISTS companies (id INT AUTO_INCREMENT PRIMARY KEY, company_id VARCHAR(40), name VARCHAR(130))")

    mycursor.execute("CREATE TABLE IF NOT EXISTS charges (id INT AUTO_INCREMENT PRIMARY KEY, company_name VARCHAR(130)," \
    "amount DECIMAL(20,2), status VARCHAR(30),created_at TIMESTAMP, paid_at TIMESTAMP )")
    #"FOREIGN KEY (company_name) REFERENCES companies(name)) ")

    print("Tablas creadas")

    mydb.close()

except Exception as e:
    print("Error al conectarse a la base de datos")
    print(e)