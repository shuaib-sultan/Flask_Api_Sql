import mysql.connector
from app.config import get_db_config
def connect_db():
  db_config=get_db_config()
  db=mysql.connector.connect(**db_config)
  return db

def query(sql,params=None,fech=True):
  db=connect_db()
  cursor=db.cursor(dictionary=True)# dictionary to return the result as dict not tuple 
  try:
    cursor.execute(sql,params or ()) # it's mean if params is null take the () [or means take the first turthly  one]
    result=cursor.fetchall() if fech else None
    last_id=cursor.lastrowid
    if not fech:# cuse the select dosn't need to commit .
      db.commit()
    return result,last_id,None
  except mysql.connector.Error as e:
    return None,None,str(e) #we return the message of error not the error it selfe 
  finally:
    cursor.close()
    db.close()

