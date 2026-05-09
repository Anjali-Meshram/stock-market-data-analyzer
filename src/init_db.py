import sqlite3

def init_db():

    # Create connection
    con = sqlite3.connect("db/market.db")

    # Open schema file
    with open("db/schema.sql", "r") as f:
        sql_script = f.read()

    # Execute SQL commands
    con.executescript(sql_script)

    # Close connection
    con.close()

    print("Database created successfully!")

if __name__ == "__main__":
    init_db()