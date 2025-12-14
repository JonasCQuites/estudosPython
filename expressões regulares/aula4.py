import re


# . ^ $ * + ? { } [ ] \ | ( )
# * 0 ou 1
# + 1 ou n
# ? 0 ou 1
# {n} 
# { min, max} 
# { 10 ,} 10 ou mais vezes 
# { ,10} 0 a 10 vezes
# { 10 } especificamente 10
# { 5 , 10} 5 a 10 vezes

"""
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
#print(re.findall(r"joão" , texto, flags=re.I))  #re.I ou re.IGNORECASE é a mesma coisa  
#print(re.sub(r"jo+ão+", "Jonas" , texto, flags=re.I)) #substitui qualquer ocorrência do João por JOnas
print(re.findall(r"jo+ão+" , texto, flags=re.I))    
print(re.findall(r"j[a-zA-z0-9]+ão+" , texto, flags=re.I))    #retorna de 1 a n repetições do que estiver no range [a-zA-z0-9]
print(re.findall(r"jo{1,}ão{1,}", texto, flags=re.I)) # essse produz o mesmo rezultado do de cima - {1,} 1 ou n vezes
print(re.findall(r"ve{3}m{1,4}", texto, flags=re.I)) # irá retornar veeem, pois o {3} especificamente 3 e's
texto2 = 'joão ama ser amado e amar, amanda'
print(re.findall(r"ama[a-z]*", texto2, flags=re.I))
print(re.sub(r"[Ff]ilhos", "chatos",  texto))

"""

texto = """

    <p>Frase 1</p> <p>Frase 2</p> <p>Frase 3</p>  <div>Frase 4</div> 

"""


print(re.findall(r'<[pdiv]+>.*<[\/pdiv]+>', texto))  #nessa busca ele busca todos os resultados, porém não separa as buscas. chamado de operador greed
print(re.findall(r'<[pdiv]+>.*?<[\/pdiv]+>', texto))  #operador ? utilizado para buscar o primeiro fechamento e terminar. operador lazzy