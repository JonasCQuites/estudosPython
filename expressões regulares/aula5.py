import re

# . ^ $ * + ? { } [ ] \ | ( )

# () grupo1 \1 retrovisor do grupo 1
# (g1) (g2)   \1->g1 \2->g2
# (g1(g2)) \1->g1 \2->g2
# (g1(g2)) (g3)  \1 \2 \3






texto = """
    <p>Frase 1</p> <p>Frase 2</p> <p>Frase 3</p>  <div>Frase 4</div> 
"""
'''


for tag in tags:
    um, dois, tres = tag
    print(tres)
'''

#print(re.sub(r'(<(.+?)>)(.+?)(<\/\2>)' , r'\1\3\4' , texto))


cpf = "140.442.257-96"

print(re.findall(r'((?:[0-9]{3}\.){2}[0-9]{3}-[0-9]{2})', cpf))