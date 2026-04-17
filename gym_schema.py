import mysql.connector

def setup_database():
    try:
        # 1. Connect to MySQL (XAMPP)
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password=""
        )
        cursor = conn.cursor()

        # 2. Create and Use Database
        cursor.execute("CREATE DATABASE IF NOT EXISTS gym_db")
        cursor.execute("USE gym_db")

        # 3. Create Tables (3NF)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ROLE (
                Role_ID INT AUTO_INCREMENT PRIMARY KEY,
                Role_Name VARCHAR(50) UNIQUE
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS USER (
                User_ID INT AUTO_INCREMENT PRIMARY KEY,
                Role_ID INT,
                Username VARCHAR(50) UNIQUE,
                Password VARCHAR(255),
                Created_At TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (Role_ID) REFERENCES ROLE(Role_ID)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS MEMBER (
                Member_ID INT AUTO_INCREMENT PRIMARY KEY,
                User_ID INT,
                First_Name VARCHAR(50),
                Last_Name VARCHAR(50),
                Contact_Number VARCHAR(20),
                Status VARCHAR(20) DEFAULT 'Active',
                FOREIGN KEY (User_ID) REFERENCES USER(User_ID) ON DELETE CASCADE
            )
        """)

        # 4. ADVANCED OBJECT: Stored Procedure (To Add Members)
        cursor.execute("DROP PROCEDURE IF EXISTS AddMember")
        cursor.execute("""
            CREATE PROCEDURE AddMember(
                IN p_user_id INT, IN p_fname VARCHAR(50), 
                IN p_lname VARCHAR(50), IN p_contact VARCHAR(20)
            )
            BEGIN
                INSERT INTO MEMBER (User_ID, First_Name, Last_Name, Contact_Number)
                VALUES (p_user_id, p_fname, p_lname, p_contact);
            END
        """)

        # 5. ADVANCED OBJECT: Function (To get Full Name)
        # Note: Must enable function creation in some setups
        cursor.execute("SET GLOBAL log_bin_trust_function_creators = 1")
        cursor.execute("DROP FUNCTION IF EXISTS GetFullName")
        cursor.execute("""
            CREATE FUNCTION GetFullName(f_name VARCHAR(50), l_name VARCHAR(50)) 
            RETURNS VARCHAR(101) DETERMINISTIC
            BEGIN
                RETURN CONCAT(f_name, ' ', l_name);
            END
        """)

        # 6. ADVANCED OBJECT: Trigger (Logs when a new user is created)
        cursor.execute("CREATE TABLE IF NOT EXISTS ACTIVITY_LOG (log_msg VARCHAR(255))")
        cursor.execute("DROP TRIGGER IF EXISTS AfterUserInsert")
        cursor.execute("""
            CREATE TRIGGER AfterUserInsert
            AFTER INSERT ON USER
            FOR EACH ROW
            BEGIN
                INSERT INTO ACTIVITY_LOG (log_msg) 
                VALUES (CONCAT('New user created: ', NEW.Username));
            END
        """)

        print("Database, Procedures, Functions, and Triggers created successfully!")
        
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        conn.close()

if __name__ == "__main__":
    setup_database()