from app.utils.response import error
def regrister_error_handler(app):
  @app.errorhandler(404)
  def not_found():
    return error("The route not found ",status=404)
  @app.errorhandler(500)
  def server_error():
    return error("Error in the server try agien later.",status=500)
  @app.errorhandler(405)
  def method_not_allowed(e):
    return error("Method not allowed", status=405)

