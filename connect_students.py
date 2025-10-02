import pyodbc

try:
    # Connection string for Windows Authentication using ODBC Driver 18
    conn_str = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=ROGERVM11;"
        "DATABASE=rogeliodb;"
        "Trusted_Connection=yes;"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )

    # Establish connection
    cnxn = pyodbc.connect(conn_str)
    print("✅ Connection successful!")

    # Create a cursor
    cursor = cnxn.cursor()

    # Run a simple query on your STUDENTS table
    cursor.execute("SELECT * FROM STUDENTS")

    # Fetch and print all rows
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    cnxn.close()

except pyodbc.Error as e:
    print("❌ Error connecting to SQL Server:", e)
