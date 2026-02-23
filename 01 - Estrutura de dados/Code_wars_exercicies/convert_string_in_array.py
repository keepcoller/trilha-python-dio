# "Robin Singh" ==> ["Robin", "Singh"]

# "I love arrays they are my favorite" ==> ["I", "love", "arrays", "they", "are", "my", "favorite"]

def string_to_array(s):
    a = s.rsplit(" ")
    return a


print(string_to_array("I love arrays they are my favorite") ) # ["Robin", "Singh"]