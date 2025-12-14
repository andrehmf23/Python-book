from tests import *
from utils import *
from scripts import *
import keyboard

os.system('cls')
while True:
    print(
'''
|===================[Command]===================|

[Number] Executar código utils
[c] Limpar Tela
[q] Sair

|===============================================|
''', end='')
    i = keyboard.read_key()
    os.system('cls')
    if i.isdigit():
        run(int(i))
    elif i == 'q':
        exit()
    elif i == 'c':
        os.system('cls')
