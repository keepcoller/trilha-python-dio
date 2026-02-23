texto = "How can mirrors be real if our eyes aren't real"

words = texto.split()

new_words=[]

for word in words:
    new_words.append(word.capitalize())

print(new_words)    

# print(" ".join(new_words))

# como eu posso escrever esse codifo d euam forma mais simples com list comrprenseion"

# def to_jaden_case(string):
#     return " ".join(word.capitalize() for word in string.split())       

# print(to_jaden_case(texto))