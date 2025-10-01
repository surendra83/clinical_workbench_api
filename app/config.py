import os
#from dotenv import load_dotenv
#load_dotenv()

DB_USER='root'
DB_PASSWORD='root123'
DB_HOST='localhost'
DB_NAME='clinicians_workbench_db'
PORT='3306'
DATABASE_URL =f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{PORT}/{DB_NAME}"

DOCUMENTS_DIR = "app/documents"
DATA_DIR = "app/documents/data"