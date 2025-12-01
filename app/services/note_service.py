from app.utils.validator import check_empty,check_error,check_syntax,check_type
from app.models.notes_models import get_note,get_notes,add_note,delete_note,update_note

def get_notes_logic():
  notes = get_notes()
  if  check_error(notes[2]):
    return False,"SQL erorr",notes[2],500
  return True,"Ritrive all note in the system .",notes[0],200

def get_note_logic(id):
  note=get_note(id)
  if check_error(note[2]):
    return False,"SQL erorr",note[2],500
  if not note[0] :
    return False, f"The note with id {id} is not exists.",[],404
  return True ,f"Retrive the note with id {id}",note[0],200


def add_note_logic(new_note):
  if not check_syntax(new_note):
    return False, "Invalid syntax try agien .",{
      "Expect":
      {"title":"Text of title [NOT EMPTY",
      "content":"Text of content [NOT EMPTY]"}} , 400
  if not check_type(new_note["title"],new_note["content"]):
    return False,"Invalid type it should to be text .",{
      "Expect":{
      "title":"Text of title [NOT EMPTY]",
      "content":"Text of content [NOT EMPTY]"}},400
  if not check_empty(new_note["title"],new_note["content"]):
    return False,"Empty field",{
      "Expect":{
        "title":"Text of title [NOT EMPTY]",
        "content":"Text of content [NOT EMPTY]"}},400
  note=add_note(new_note["title"], new_note["content"])
  if check_error(note[2]):
    return False,"SQL erorr",note[2],500
  new_note=get_note_logic(note[1])
  return True,"The note add successfully",new_note[2],201

def updat_note_logic(id,new_note):
  if not check_syntax(new_note):
    return False,"Invalid syntax try agien .",{
      "Expect":
      {"title":"Text of title [NOT EMPTY",
      "content":"Text of content [NOT EMPTY]"}},400
  if not check_type(new_note["title"],new_note["content"]):
    return False,"Invalid type it should to be text .",{
      "Expect":
      {"title":"Text of title [NOT EMPTY",
      "content":"Text of content [NOT EMPTY]"}},400
  if not check_empty(new_note["title"],new_note["content"]):
    return False,"Empty field",{
      "Expect":
      {"title":"Text of title [NOT EMPTY",
      "content":"Text of content [NOT EMPTY]"}},400
  note=update_note(id,new_note["title"],new_note["content"])
  if  check_error(note[2]):
    return False,"SQL erorr",note[2],500
  new_note=get_note_logic(id)
  if not new_note[2]:
    return new_note
  return True,"Note updated successfully .",new_note[2],201

def delete_note_logic(id):
  note=get_note_logic(id)
  if not note[2]:
    return note
  note=delete_note(id)
  if check_error(note[2]):
    return False,"SQL erorr",note[2],500
  return True,[],"The note deleted successfully .",200
