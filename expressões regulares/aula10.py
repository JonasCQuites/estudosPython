# 0.0.0.0  255.255.255.255
# 140.442.257-96


import re
from pprint import pprint 

cpf = "140.442.257-96"

cpf_reg_exp= re.compile(r'^((?:\d{3}\.){2}\d{3}-\d{2}$)$')

# print(cpf_reg_exp.search(cpf))


    
ip_reg_exp = re.compile(r'''
    
    ^
    (?:
        (?:
            25[0-5] | # 250 - 255
            2[0-4][0-9]|
            1[0-9][0-9]|
            [1-9][0-9]|
            [0-9]
        )
        \.?
    ){4}
    \b
    $
                        ''', flags=re.X)


ip_reg_exp = re.compile(r'^(?:(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\.?){4}\b$')

for i in range(301):
    ip = f'{i}.{i}.{i}.{i}'
    print(ip , ip_reg_exp.findall(ip))
    