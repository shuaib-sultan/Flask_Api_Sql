from flask import jsonify
def success(message,data,status=200):
  return jsonify( {
    "status":'success',
    "message":message,
    "data":data
  }),status

def error(message,data=None,status=400):
  if data:
    return jsonify({
      "status":"error",
      "message":message,
      "data":data
          }
    ),status
  return jsonify ({"status":"error",
          "message":message}),status