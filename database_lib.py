import sqlite3

from sqlite3 import Error

#USAGE:
#import database_lib as db  # Κάνουμε import το αρχείο με alias 'db'

def create_connection(path, verbose=0):
    """
    Δημιουργεί σύνδεση με τη βάση δεδομένων.
    verbose: 0 για σιωπηλή λειτουργία, 1 για εκτύπωση μηνυμάτων επιτυχίας.
    """
    connection=None
    try:
        connection=sqlite3.connect(path)
        if verbose:
            print("Connection to Database Succesful")
    except Error as e:
        print(f"The error '{e}' occured")
    return connection


def execute_query(connection,query,verbose=0):
    """
    Εκτελεί queries εγγραφής/τροποποίησης (INSERT, UPDATE, DELETE).
    """
    cursor=connection.cursor()
    try:
        cursor.execute(query)
        connection.commit()
        if verbose:
            print(f"Query '{query}' executed succesfully")
    except Error as e:
        print(f"The error '{e}' occured")


def execute_query_read(connection,query,verbose=0):
    """
    Εκτελεί queries ανάγνωσης (SELECT).
    Επιστρέφει τα ονόματα των στηλών και τα αποτελέσματα.
    """
    cursor=connection.cursor()
    try:
        cursor.execute(query)
        result=cursor.fetchall()
        column_names=[description[0] for description in cursor.description]
        if verbose:
            print(f"Read Query '{query}' executed successfully. Rows fetched: {len(result)}")
        return column_names,result
    except Error as e:
        print(f"The error '{e}' occured")
        return None, None # Καλό είναι να επιστρέφει κάτι συγκεκριμένο σε λάθος
