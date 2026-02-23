# total = 0
# a = [[1,5,7],9,[1,2],50]
# for item in a:
#     if isinstance(item, list):
#         for i in item:
#             total +=i**2
#     else:
#         total += item**2        
# print(total)  # 165

# #exercicio 2#

# sheep = [True,  True,  True,  False,
#                   True,  True,  True,  True ,
#                   True,  False, True,  False,
#                   True,  False, False, True ,
#                   True,  True,  True,  True ,
#                   False, False, True,  True ]


# print(sheep.count(True))  # 17

# #ecercicise 3

# string = "Dermatoglyphics"
# def is_isogram(string):
#     for letra in string:    
#         if string.lower().count(letra.lower()) > 1:
#             return print(False)
#     return print(True)

# is_isogram(string)  # True



# exercicio 4-Write a function that removes the spaces from the string, then return the resultant string.

# Examples (Input -> Output)


# string = "8 j 8   mBliB8g  imjB8B8  jl  B"
# def no_space(string):
#     return string.replace(" ", "")


l =[1,2,'a','b']


def filter_list(l):
    'return a new list with the strings filtered out'
    lista = []
    result =[]
    for value in l:
        if isinstance(value, (float,int)):
            lista.append(value)
    return lista



print(filter_list(l))  # [1, 2]