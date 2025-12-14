# re.A --> ASCII
# re.I --> IGNORECASE
# re.M --> Multiline --> ^ $
# re.S --> Dotall


import re

cpf  = '''
131.768.434-09  José antonio 
055.123.050-50  Maria antonieta
955.123.060-90 Luiz Fernando

'''
cpfs = re.findall(r'(^(?:\d{3}\.){2}\d{3}\-\d{2})', cpf, flags=re.M)

print(cpfs)