"""MySQL DB Script For TCG(Win).
@created: 30/10/23 at 12:45:35
@author: Virosh"""
#from curses import meta
import os
from os.path import exists
import time
import mysql.connector
from mysql.connector import errorcode
from dotenv import load_dotenv

''' Whats the idea behind the db?
- Save filenames with date and model used? File indexer?
- Easier to save data to db instead of file?
- How to retrieve data?
- Will data be printed to terminal or something else (GUI)?
- Why save to db when saving to file simpler?
- Can save to DB using TEXT, but Idk.
'''
# Get password without leaving .env open after function exec.
def getPass():
    load_dotenv()
    rpass = os.getenv('MYSQL_ROOT_PASS')
    return rpass

# Setup DB Connection Variables
host = 'localhost'
user = 'root'
p = getPass()
database = 'chatgpt'
login_path = 'tcgapp'

'''
Create persistant Connection to db;
If run from function, connection will close
as soon as function is completed.
'''
# Running Function getDBVars too many times!!!
db = mysql.connector.connect(
    host=host,
    user=user,
    password=p,
    database=database)

# Persistent cur, will it truly be closed after cur.close() in function?
cur = db.cursor()

def checkConn():
    print(db)

def checkCur():
    print(cur)

# https://stackoverflow.com/questions/8263371/how-can-prepared-statements-protect-from-sql-injection-attacks
# https://stackoverflow.com/questions/71604741/sql-sanitize-python
# https://stackoverflow.com/questions/775296/mysql-parameterized-queries
def sanitizeInput(input):
    ...

# https://stackoverflow.com/questions/67595947/create-table-and-insert-using-variable/67596012#67596012
# Currently passing in params results in errors or undefined behaviour,
# Options are to create Dynamic SQL Prepared Variables/Statements.
# Or be more direct?

def dropDB():
    sql = "DROP DATABASE chatgpt;"
    cur.execute(sql)

def createDB():
    sql = "CREATE DATABASE IF NOT EXISTS chatgpt"
    cur.execute(sql)

def useDB():
    sql = f"USE {database}"
    cur.execute(sql)

def createTables():
    useDB()
    response_table_sql = """CREATE TABLE IF NOT EXISTS response (
        id INT AUTO_INCREMENT PRIMARY KEY,
        question TEXT NOT NULL,
        answer TEXT NOT NULL,
        metadata_id INT,
        tokens_id INT);
        """

    metadata_tbl_sql = """CREATE TABLE IF NOT EXISTS metadata (
        id INT AUTO_INCREMENT PRIMARY KEY,
        querier VARCHAR(20) NOT NULL,
        model VARCHAR(25) NOT NULL,
        time TIME NOT NULL,
        date DATE NOT NULL,
        response_id INT,
        tokens_id INT);
        """

    usage_tbl_sql = """CREATE TABLE IF NOT EXISTS tokens (
        id INT AUTO_INCREMENT PRIMARY KEY,
        prompt_tokens INT,
        completetion_tokens INT,
        total_tokens INT,
        response_id INT,
        metadata_id INT);
        """

    # unix_timestamp is redundant
    file_tbl_sql = """CREATE TABLE IF NOT EXISTS file (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        unix_timestamp INT NOT NULL);
        """

    # Create Tables
    cur.execute(response_table_sql)
    cur.execute(metadata_tbl_sql)
    cur.execute(usage_tbl_sql)
    cur.execute(file_tbl_sql)

def createForeignKeys():
    useDB()
    fnx_keys_response = """ALTER TABLE response
        ADD FOREIGN KEY (tokens_id) REFERENCES tokens(id),
        ADD FOREIGN KEY (metadata_id) REFERENCES metadata(id);"""

    fnx_keys_metadata = """ALTER TABLE metadata
        ADD FOREIGN KEY (tokens_id) REFERENCES tokens(id),
        ADD FOREIGN KEY (response_id) REFERENCES response(id);"""

    fnx_keys_usage = """ALTER TABLE tokens
        ADD FOREIGN KEY (response_id) REFERENCES response(id),
        ADD FOREIGN KEY (metadata_id) REFERENCES metadata(id);"""

    # Create Foreign Keys for Tables
    cur.execute(fnx_keys_response)
    cur.execute(fnx_keys_metadata)
    cur.execute(fnx_keys_usage)

def createIndex():
    useDB()
    indx_sql = ["CREATE INDEX idx_response_id ON metadata(response_id);",
    "CREATE INDEX idx_response_id ON tokens(response_id);",
    "CREATE INDEX idx_metadata_id ON response(metadata_id);",
    "CREATE INDEX idx_metadata_id ON tokens(metadata_id);",
    "CREATE INDEX idx_tokens_id ON response(tokens_id);",
    "CREATE INDEX idx_tokens_id ON metadata(tokens_id);"]

    for sql in indx_sql:
        cur.execute(sql)

def showDBS():
    cur.execute("SHOW DATABASES;")
    print(cur)
    for i in cur:
        print(i)

def showTables():
    cur.execute('SHOW TABLES;')
    print(cur)
    for i in cur:
        print(i)
        
# will need to find a way to use logCreationTime.ps1 script to get
# time and date values.
# https://dev.mysql.com/doc/refman/8.0/en/date-and-time-types.html
# Will need to determine use case and implementation for STR_TO_DATE().
def insertLogs():
    # Take from os.system('powershell ls') and parse into db
    # Take logCreationTime.ps1 and parse into db
    ...

def backupDB():
    # File naming and Path
    date = time.strftime('%d-%m-%Y')
    tme = time.strftime('%H:%M:%S').replace(':','')
    path = os.getcwd()+'/Backups/'
    file = database+'_'+tme+'_'+date+'.sql'
    fpath = path+file.replace('\\','/')

    # https://stackoverflow.com/questions/25349747/where-is-my-cnf-equivalent-file-on-windows
    # Setup mysqldump command
    mysqldmp = f'mysqldump --login-path={login_path} -u {user} {database} > {fpath}'

    # Check for Backups dir
    checkdir = exists(path)

    #TODO Need to check if files are empty,
    # and check for errors, if so don't create backup.
    if checkdir == True:
        print(f'#-> ./Backups/ Folder exists: Making Backup of {database}')
        os.system(mysqldmp)

    else:
        print(f'#-> Creating dir: {path} and Making Backup of {database}')
        os.mkdir(path)
        os.system(mysqldmp)

def main():
    dropDB()
    showDBS()
    createDB()
    showDBS()
    createTables()
    showTables()
    db.commit()
    cur.close()
    db.close()

if __name__ == "__main__":
    main()
