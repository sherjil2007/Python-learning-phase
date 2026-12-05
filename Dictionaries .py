# # # # #  Dictionaries

# # # # dict_a ={ "key": "value" }   # Create a dictionary with a key-value pair
# # # # print(dict_a)


# # # # dict_b = { 
# # # #     "name": "John",
# # # #     "age": 30, 
# # # #     "city": "New York" } 
# # # #      # Create a dictionary with multiple key-value pairs

# # # # print(dict_b)
# # # # print(dict_b["name"])  # Accessing a value using its key
# # # # print(dict_b["age"])   # Accessing another value using its key
# # # # print(dict_b["city"])  # Accessing another value using its key

# # # # print(dict_b.get("date"))  # Accessing a value using its key, returns None if key doesn't exist

# # # dictionary = { 
# # #     "name": "syed sherjil shah",
# # #     "age": (20, 22, 23),
# # #     "city": "swat,mingora,islamabad",
# # #     "gender": "male,female",
# # #     "height": (5.11, 6, 5.9),
# # #     "weight":(62, 70, 80)
# # #     }
# # # print(dictionary)
# # # print(dictionary["name"])
# # # print(dictionary["age"][1])
# # # print(dictionary["city"][0])
# # # print(dictionary["gender"][0])
# # # print(dictionary["height"][1])
# # # print(dictionary["weight"][0])


# #         # now we use built-in methods for dictionary
  

# dict_a = {  
#             "car": "model",
#              "year": 2020,
#              "color": "red",
#              "type": "sedan",
#              "mileage": 30,

#           } 

# # # if i want to get all the keys of the dictionary i can use the keys() method
# # print(dict_a.keys())
# # a,b,c,d,e = dict_a.keys()
# # print(a)
# # print(b)
# # print(c)
# # print(d)
# # print(e)

# # print("---------------------------------------------------")

# # # if i want to get all the values of the dictionary i can use the values() method
# # print(dict_a.values())
# # f,g,h,i,j = dict_a.values()
# # print(f)
# # print(g)
# # print(h)
# # print(i)
# # print(j)


# # we can also use pop() method to remove a key-value pair from the dictionary
# print(dict_a)
# dict_a.pop("year")  # removes the key-value pair with key "year"
# print(dict_a)
# # we can also use popitem() method to remove the last key-value pair from the dictionary
# print(dict_a)
# dict_a.popitem()  # removes the last key-value pair
# # we can also use clear() method to remove all the key-value pairs from the dictionary
# print(dict_a)
# dict_a.clear()  # removes all key-value pairs from the dictionary
# print(dict_a)
