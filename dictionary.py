# Dictionary = giving value to items/keys/things (giving meaning like a dictionary)
dic = {"a": 0, "h":1, "i":2, "q":7} # key:value (key:value pairs)
print(dic["q"]) # how to search a dictionary

# dictionary is ordered, changeable and dosen't allow duplicates
dic = {"a": 0, "h":1, "i":2, "q":7, "q":9} # no dupes, it will use the most recent value instead
print(dic["q"])
(dic["q"]) = 10 # changeable
print(dic["q"])

# Another way of writing a dictionary
d = {
    "i":1,
    "f":11.23,
    "b":True,
    "s":"tada"
}
print(type(d))

# Creating a dictionary with constructor
thisD = dict(name = "John", age = 20, country = "xyz")
print(thisD)

# How to access dictionary items
print(thisD["name"]) 
print(thisD.get("name")) # .get 

# Finding all the keys in a dictionary
x = thisD.keys()
print(x)
# Finding all the values in a dictionary
y = thisD.values()
print(y)
# Finding both
items = thisD.items()
print(items)

# Test
if "q" in thisD: # it looks up the keys by default
    print("Yes")
else:
    print("No")

if "q" in thisD.values(): # it looks up the values
    print("Yes")
else:
    print("No")

# How to access dictionary items that does not exist
#print(thisD["namex"]) # results in error
print(thisD.get("namex"))
print(thisD.get("namex", "N/A"))

# Adding/Updating Dictionaries
thisD["name"] = "doe"
thisD.update({"name":"john}"}) # .update 
# updating/adding multiple values
thisD.update({"name":"john", "new": 222})
thisD.update(name = "new name", new3 = 3333)

# Removing items from dictionary
# removes an item with a specified key
#thisD.pop("new3")
# removes the last inserted item
#thisD.pop()
# removes an item using del
#del thisD["new"]
# Clearing the dictionary
#thisD.clear()
# deleting the dictionary
#del thisD

# Looping through dictionary
thisA = {"1":11, "2":22}
for x in thisA:
    print(x, thisA[x]) # treat x as an index

# Same way as above (Other ways of looping)
for key in thisA.keys():
    print(key)
for value in thisA.values():
    print(value)
for key, value in thisA.items():
    print(key,value)