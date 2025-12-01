from app.models.database import query
def get_notes():
  sql="select * from note ;"
  result=query(sql)
  return result

def get_note(id):
  sql="select * from note where id = %s ;"
  res=query(sql,(id,))
  return res

def add_note(title,content):
  sql="insert into note(title,content) values(%s,%s);"
  res=query(sql,(title,content,)or(),False)
  return res

def update_note(id,title,content):
  sql="update note set title = %s, content=%s where id=%s"
  res=query(sql,(title,content,id,)or(),False)
  return res

def delete_note(id):
  sql="delete from note where id = %s"
  res=query(sql,(id,),False)
  return res