l = [1,2,3,4,5]

for i in l:
  if (lambda x : (x % 2) == 1)(i):
    print("True")
  else :
    print("False")
  
