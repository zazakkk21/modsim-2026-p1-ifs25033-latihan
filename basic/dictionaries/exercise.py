phonebook = {  
    "John" : 938477566,
    "Jack" : 938377264,
    "Jill" : 947662781
} 

phonebook.update({"Jake" : 938273443})
del phonebook["Jill"]

if "Jake" in phonebook :
  print("Jake is listed in the phonebook.")

if "Jake" not in phonebook :
  print("Jake is not listed in the phonebook.")

print(phonebook)