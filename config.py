from dotenv import load_dotenv
import os
load_dotenv()

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = "crud_task2"

SESSION_SECRET_KEY = os.getenv("SESSION_SECRET_KEY")