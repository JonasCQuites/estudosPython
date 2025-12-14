import re

email = "jonascquites@gmail.com.br89"


validacaoEmail = re.findall(r"[a-z].+@[a-z].+\.[a-z]+",email)
print(validacaoEmail)
if email == validacaoEmail[0]:
    print("Email válido")
else:
    print('Email inválido')