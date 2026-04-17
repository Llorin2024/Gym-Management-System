import mysql.connector

try:
    # This connects to the database you just created in the Command Prompt
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",      # Default XAMPP password is empty
        database="gym_db"
    )

    if connection.is_connected():
        print("Success! Python is now connected to your MariaDB Gym Database.")
        
        # This part asks the database for the roles you inserted
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM ROLE")
        for role in cursor.fetchall():
            print(f"Role ID: {role[0]}, Name: {role[1]}")

except mysql.connector.Error as err:
    print(f"Error: {err}")

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
