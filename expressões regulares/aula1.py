import re

string = "Este é um teste de expressões regulares teste"

print(re.search(r'teste', string))
print(re.findall(r'teste', string))
print(re.sub(r'teste','1=dlasm', string))

regexp = re.compile(r'teste')
print(regexp.search(string))
print(regexp.findall(string))
print(regexp.sub('QWEQWEQW', string, count=1))
