from flask import Blueprint,request
from app.utils.response import success,error
from app.services import note_service

note_root=Blueprint("note",__name__)
@note_root.route("/")
def home():
  return success("This is the home route of note API",{
    "All routes":{
    "/notes && GET method":"To retrive all the note in our system.",
    "/note/integer<id> && GET method":"To retrive the note by its id .",
    "/note && POST method":"To add one note to the system . ",
    "/note/integer<id> && PUT method":"To update one note by id.",
    "/note/interger<id> && DELETE method":"To delete one note by id."
  }},200 )
@note_root.route("/notes")
def retrive_notes():
  status=note_service.get_notes_logic()
  if not status[0]:
    return error(status[1],status[2],status[3])
  return success(status[1],status[2],status[3])

@note_root.route("/note/<int:id>")
def retrive_note(id):
  status=note_service.get_note_logic(id)
  if not status[0]:
    return error(status[1],status[2],status[3])
  return success(status[1],status[2],status[3])

@note_root.route("/note",methods=["POST"])
def add_note_():
  new_note= request.get_json()
  status=note_service.add_note_logic(new_note)
  if not status[0]:
    return error(status[1],status[2],status[3])
  return success(status[1],status[2],status[3])

@note_root.route("/note/<int:id>",methods=["PUT"])
def update_note_(id):
  new_note=request.get_json()
  status=note_service.updat_note_logic(id,new_note)
  if not status[0]:
    return error(status[1],status[2],status[3])
  return success(status[1],status[2],status[3])

@note_root.route("/note/<int:id>",methods=["DELETE"])
def delete_not_(id):
  status=note_service.delete_note_logic(id)
  if not status[0]:
    return error(status[1],status[2],status[3])
  return success(status[1],status[2],status[3])