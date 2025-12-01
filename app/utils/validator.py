def check_type(one,two):
  if type(one) is str and type(two)is str:
    return True
  return False

def check_empty(one , tow):
  if one and tow:
    return True
  return False

def check_syntax(one):
  if "title"in one.keys() and "content" in one.keys():
    return True
  return False

def check_error(one):
  if one is not None:
    return True
  return False
