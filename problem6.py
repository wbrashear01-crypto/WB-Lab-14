def union(l1,l2):
  '''
  list, list --> list
  This function takes in two lists, l1 and l2, and will
  return a sorted list consisting of all elements from l1 and l2 without duplicates.
  
  >>> union([1,2,3,5],[3,4,5])
  [1,2,3,4,5]
  >>> union([-13,32,52,1],[34,2,5])
  [-13,1,2,5,32,34,52]
  >>> union([],[])
  []
  >>> union([1,2],[3,4])
  [1,2,3,4]
  >>> union([5,4,3],[2,1,0])
  [0,1,2,3,4,5]
  '''
  hooray=[]
  for cookies in l1:
    hooray.append(cookies)
  for cookies in l2:
    if cookies not in hooray:
      hooray.append(cookies)
  hooray.sort()
  return hooray
  
  
