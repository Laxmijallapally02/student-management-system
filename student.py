import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="*#LAXMI232k6#*",   # change this
        database="studentdb"
    )

    cursor = db.cursor()
    print("Connected successfully!")

except mysql.connector.Error as err:
    print("Connection Error:", err)
    exit()

while True:
    print("\n1.Add 2.Display 3.Search 4.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        try:
            sid = int(input("Enter ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            course = input("Enter Course: ")
            marks = int(input("Enter Marks: "))

            sql = "INSERT INTO students VALUES (%s,%s,%s,%s,%s)"
            values = (sid, name, age, course, marks)

            cursor.execute(sql, values)
            db.commit()
            print("Student added!")

        except Exception as e:
            print("Error:", e)

    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        for row in cursor.fetchall():
            print(row)

    elif choice == "3":
        sid = int(input("Enter ID: "))
        cursor.execute("SELECT * FROM students WHERE id=%s", (sid,))
        print(cursor.fetchone())

    elif choice == "4":
        break

    else:
        print("Invalid choice")