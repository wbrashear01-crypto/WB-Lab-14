def contains(l1,l2):
  """
  list, list --> Boolean
  This function takes in two lists, l1 and l2, and 
  will return True if all of the elements of l1 are in l2, False otherwise.
  
  >>> contains([],[1,2,3])
  True
  >>> contains([],[])
  True
  >>> contains([1],[])
  False
  >>> contains([5],[5])
  True
  >>> contains([1,2,3],[3,2,4])
  False
  >>> contains([1,2,3,4],[32,3,5])
  False
  >>> contains([1,2],[4,2,56,1])
  True
  >>> contains([1,1],[1,6,2])
  False
  """
  yay=[]
  for cookies in l2:
    yay.append(cookies)
  for cookies in l1:
    if cookies in yay:
      yay.remove(cookies)
    else:
      return False
  return True
  
