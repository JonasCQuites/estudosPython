# . ^ $ * + ? { } [ ] \ | ( )
# | OU
# . qualquer coisa com exceção da quebra de linha
# [] conjunto de caracteres

import re

texto = '''
João trouxe    flores para sua amada namorada em 10 de janeiro de 1970,
Maria era o nome dela.


Foi um ano excelente na vida de joão. Teve 5 filhos, todos adultos atualmente, adubo, adultério, jorge, jovem, maravilha, mar, martinho.
maria, hoje sua esposa, ainda faz aquele café com pão de queijo nas tardes de
domingo. Também né! Sendo a boa mineira que é, nunca esquece seu famoso
pão de queijo.
Não canso de ouvir a Maria:
"Joooooooooãooooooo, o café tá prontinho aqui. Veeemm"!
'''



print(re.findall(r"João|joão" , texto)) #Esse
print(re.findall(r"[Jj]oão" , texto))  #E esse são retornam a mesma pesquisa
print(re.findall(r"[a-z]oão" , texto))  # Pode ser usado como range de a-z minusculos
print(re.findall(r"[a-zA-Z]oão" , texto))  # Aqui retorna todos os resultados qualquer coisa entre a e z maiúsculos e minusculos

# também pode ser utilizado com flags para ignirar o case sensitive

print(re.findall(r"João|maria" , texto, flags=re.I))  #re.I ou re.IGNORECASE é a mesma coisa