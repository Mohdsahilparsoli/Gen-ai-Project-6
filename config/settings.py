from dotenv import load_dotenv
import os

load_dotenv()

mongourl = os.getenv("MONGO_DB_URL")
dbname = os.getenv("MONGO_DB_NAME")
jwt_pass= os.getenv("JWT_PASSWORD")