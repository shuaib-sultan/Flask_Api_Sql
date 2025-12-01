from password import DB_pass
class Config :
  DB_host="localhost"
  DB_user="root"
  DB_password=DB_pass
  DB_name='notes'

def get_db_config():
  return {
    "host": Config.DB_host,
        "user": Config.DB_user,
        "password": Config.DB_password,
        "database": Config.DB_name
        }