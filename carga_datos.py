import mysql.connector
import csv

with open('data_prueba_tecnica.csv', newline='') as archivo_csv:
    print("Inicio")
    lector_csv = csv.reader(archivo_csv, delimiter=',')
    lector = csv.DictReader(archivo_csv)
    try:
        mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="db"
        )
        mycursor = mydb.cursor()

        for fila in lector:
        

            sql = " INSERT INTO data_prueba" \
            " (id,company_name,company_id,amount,status,created_at,paid_at ) values" \
            " ( %s,%s,%s,%s,%s,%s,%s)"
            
            pagado = fila["paid_at"]
            if pagado=="" :
                pagado = None
            amount = fila["amount"]
            if float(amount) > 10000000000:
                amount = "0.0"


            val = ( fila["id"],fila["name"],fila["company_id"],amount, fila["status"],fila["created_at"], pagado)
            mycursor.execute(sql,val)
            mydb.commit()

        query = "SELECT company_name, amount,status, created_at,paid_at FROM data_prueba"
        mycursor.execute(query)
        result = mycursor.fetchall()

        sql = " INSERT INTO charges" \
            " (company_name,amount,status,created_at,paid_at ) values" \
            " ( %s,%s,%s,%s,%s)"
        
        mycursor.executemany(sql,result)
        mydb.commit()

        sql = "INSERT INTO companies (company_id , name) values (%s,%s)"
        val =[("cbf1c8b09cd5b549416d49d220a40cbd317f952e","MiPasajefy"),
            ("8f642dc67fccf861548dfe1c761ce22f795e91f0","Muebles chidos")]
        mycursor.executemany(sql,val)
        mydb.commit()

        mydb.close()
        print("Datos cargados")

    except Exception as e:
        print("Error al conectarse a la base de datos")
        print(e) 
    


#-m pip install mysql-connector-python 
