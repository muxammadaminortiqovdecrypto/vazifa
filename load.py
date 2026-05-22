from dotenv import load_dotenv
import os

load_dotenv()

Bot_TOKEN = os.getenv("Bot_Token")
DB_user = os.getenv("DB_User")
DB_password = os.getenv("DB_password")
DB_host = os.getenv("DB_host")
DB_port = os.getenv("PORT")
DB_name = os.getenv("DB_Name")
