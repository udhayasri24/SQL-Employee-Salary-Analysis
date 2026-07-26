import pymysql

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="testdb"
)

cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employee (
    id INT,
    name VARCHAR(50),
    salary INT
)
""")

# Insert data
employees = [
    (1, 'dhaya', 45000),
    (2, 'jnanesh', 60000),
    (8, 'amit', 70000),
    (3, 'jnanesh', 60000),
    (4, 'jithu', 100000)
]

cursor.executemany(
    "INSERT INTO employee (id, name, salary) VALUES (%s, %s, %s)",
    employees
)

connection.commit()

# Get top 3 salary ranks
cursor.execute("""
SELECT *
FROM (
    SELECT
        id,
        name,
        salary,
        DENSE_RANK() OVER (ORDER BY salary DESC) AS ranking
    FROM employee
) ranked
WHERE ranking <= 3
""")

for row in cursor.fetchall():
    print(row)

cursor.close()
connection.close()