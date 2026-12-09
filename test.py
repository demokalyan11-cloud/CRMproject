import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="CRM.DB",
        user="postgres",
        password="123456",
        port="5432"
    )

    print("PostgreSQL Connected Successfully!")

    conn.close()

except Exception as e:
    print("Connection Failed")
    print(e)