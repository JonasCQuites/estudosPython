import re
from pprint import pprint 

texto = '''
ONLINE  192.168.0.1 GHIJK active
OFFLINE  192.168.0.2 GHIJK inactive
OFFLINE  192.168.0.3 GHIJK active
ONLINE  192.168.0.4 GHIJK active
ONLINE  192.168.0.5 GHIJK inactive
OFFLINE  192.168.0.6 GHIJK active
'''

# pprint(re.findall(r'\w+\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+(\w+)', texto))
'''Retorno regex acima
    [
    'ONLINE  192.168.0.1 GHIJK',
    'OFFLINE  192.168.0.2 GHIJK',
    'OFFLINE  192.168.0.3 GHIJK',
    'ONLINE  192.168.0.4 GHIJK',
    'ONLINE  192.168.0.5 GHIJK',
    'OFFLINE  192.168.0.6 GHIJK'
    ]
'''

#postive lookahead
# retorna apenas os ips que estão active no final(?=active)
# pprint(re.findall(r'\w+\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+(?=active)', texto))
# retorno regex acima
# ['192.168.0.1', '192.168.0.3', '192.168.0.4', '192.168.0.6']


#negative lookahead
# retorna apenas os ips que não estão active no final(?!active)
# pprint(re.findall(r'\w+\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+(?!active)', texto))
# retorno regex acima
'''
    ['192.168.0.2', '192.168.0.5']
'''
# pprint(re.findall(r'(?=.*[^in]active).+', texto))


# Positive lookbehind
# pprint(re.findall(r'(\w+)(?<=ONLINE)\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+\w+', texto))
# Negative lookbehind
# pprint(re.findall(r'(\w+)(?<!ONLINE)\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+\w+', texto))

# Positive lookbehind
# pprint(re.findall(r'(\w+)(?<=OFFLINE)\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+\w+', texto))
# Negative lookbehind
# pprint(re.findall(r'(\w+)(?<!OFFLINE)\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+\w+', texto))

pprint(re.findall(r'\w+(?<=ONLINE).+(?<=[^in]active)', texto))
