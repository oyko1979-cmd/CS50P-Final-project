import pyodbc
import sys
import configparser



def main():
    get_choice()

# ----- Menu // Handler ----- #
def get_choice():
    while True:

        print("Database-Tool:\n[a] - Choose a Player by Name\n[b] - Change a Players Value\n[c] - Exit")
        choice = input(">: ").lower()

        if choice == "a":
            char_name = get_charname()
            player_stats = get_player_stats(char_name)
        
            if player_stats is not None:
                print (f"UID: {player_stats[0]} | PID: {player_stats[1]} | Admin: {player_stats[2]} | Name: {player_stats[3]} | Class: {player_stats[4]} | Level: {player_stats[5]}")
            else:
                print ("Player does not exist")

        elif choice == "b":
            result = get_value()
            if result is None:
                continue
            pid, field_choice, value = result
            change_player_stats(pid, field_choice, value)

        elif choice == "c":
            sys.exit()
        else:
            print("Invalid input")


# ----- configparser setup/loading config from config.ini ----- #
config = configparser.ConfigParser()
config.read("config.ini")


# ----- Connection String ----- #
uid = config['Database']['UID']
pwd = config['Database']['PWD']

# ----- SQL Auth Connection ----- #
sql_connection_string = (
    f"DRIVER={config['Database']['Driver']};"
    f"SERVER={config['Database']['Server']};"
    f"DATABASE={config['Database']['Database']};"
    f"UID={uid};"
    f"PWD={pwd};"
    f"TrustServerCertificate={config['Database']['TrustServerCertificate']};"
)
# ----- Windows Auth Connection ----- #
windows_connection_string = (
    f"DRIVER={config['Database']['Driver']};"
    f"SERVER={config['Database']['Server']};"
    f"DATABASE={config['Database']['Database']};"
    f"TrustServerCertificate={config['Database']['TrustServerCertificate']};"
    f"Trusted_Connection={config['Database']['TrustedConnection']};"
)


# ----- Check if Windows or SQL Auth ----- #
def get_connection():
    if not uid and not pwd:
        return windows_connection()
    else:
        return sql_connection()

def sql_connection():
    return pyodbc.connect(sql_connection_string)

def windows_connection():
    return pyodbc.connect(windows_connection_string)


# ----- Asking the User for a Charakter Name ----- #
def get_charname():
    return input("Charanme: ")


def get_value():
    choices = ["1", "2", "3", "4"]
    pid = int(input("Insert Player PID: "))
    field_choice = input("[1] - Admin\n[2] - Name\n[3] - Level\n[4] - Return\n Choose Value: ").strip()

    if field_choice == "4":
        return None
    elif field_choice not in choices:
        print("Invalid Input")
        return None
    else:
        value = input("Insert new Value: ")
        return pid, field_choice, value


# ----- Gets the Player Stats by Charakter Name ----- #
def get_player_stats(charname):
    cursor = None
    connection = None

    try:
        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute("""
        SELECT UID, PID, Admin, Name, Class, Level
        FROM Kal_db.dbo.Player
        WHERE Name = ?
        """, charname)

        result = cursor.fetchone()

        if result is None:
            return None

        return result
    
    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# ----- Changes Player stats in the Database ----- #
def change_player_stats(pid, field_choice, value):
    cursor = None
    connection = None

    try:
        fields = {
            "1": ("Admin", int),
            "2": ("Name", str),
            "3": ("Level", int),
        }
        if field_choice not in fields:
            print("Invalid Input: Choose 1 (Admin), 2 (Name), or 3 (Level)")
            return

        column, convert = fields[field_choice]
        new_value = convert(value)

        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute(
            f"UPDATE kal_db.dbo.Player SET {column} = ? WHERE PID = ?",
            new_value,
            pid,
        )
        rows = cursor.rowcount
        if rows == 0:
            print("PID does not exist")
            return

        connection.commit()
        print("Successfully updated Player")

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()



if __name__ == "__main__":
    main()