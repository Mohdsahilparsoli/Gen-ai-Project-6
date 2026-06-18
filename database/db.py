from pymongo import MongoClient
from config.settings import mongourl, dbname

client = MongoClient(mongourl)

db = client[dbname]

employee_data = db["employee"]
employe_auth = db["employee_auth"]
