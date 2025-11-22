# Python Tasks File

# 1. Variables of different types
string_var = "Hello"
integer_var = 10
float_var = 3.14
bool_var = True
list_var = [1, 2, 3]
dict_var = {"a": 1, "b": 2}
tuple_var = (1, 2, 3)
none_var = None

# 2. Comparisons
print(5 > 3)
print("a" < "b")
print(True == 1)
print([1, 2] == [1, 2])
print({"a": 1} == {"a": 1})
print((1, 2) < (1, 3))

# Strings
num_str = str(125)
print(num_str, type(num_str))

message = "Hi, my name is Python!"
message = message.replace("y", "0").replace("i", "1")
print(message)

split_test = "This is a split test"
words = split_test.split()
string_join = " ".join(words)
print(string_join)
print(len(string_join))

# Lists
list_append = [1, 2, 3]
list_append.append(4)
list_append.append(5)
print(list_append)

list_extend = [4, 5, 6]
list_extend.extend([7, 8, 9])
print(list_extend)

print(list_extend.index(6))
print(len(list_append))

# Dictionaries
dict_test = {"car": "Toyota", "price": 4900, "where": "EU"}
print(dict_test["car"])
print(dict_test["where"])

print(dict_test.keys())
print(dict_test.values())
print(dict_test.items())
