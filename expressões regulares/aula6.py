import re
#Meta Caracteres:
# ^ --> começa com 
# [^a-z] -> Negação
# $ -> termina com

cpf = "140.442.257-96"

print(re.findall(r'^((?:[0-9]{3}\.){2}[0-9]{3}-[0-9]{2})$', cpf)) #minha expressão regular começa com 
print(re.findall(r'[^a-z]+', cpf))