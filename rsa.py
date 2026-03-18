from os import error
import random
from sys import setrecursionlimit

setrecursionlimit(1000000007)

def gcd(a, b):
    if b > a:
        a, b = b, a
    while b != 0:
        a, b = b, a % b

    return a

def crivo(n):
    # True representa primo
    lista_crivo = [ True ] * (n + 1)
    lista_crivo[0] = False
    lista_crivo[1] = False
    primes = []
    for i in range(2, n+1):
        if lista_crivo[i]:
            primes.append(i)
            j = i * 2
            while j <= n:
                lista_crivo[j] = False
                j += i

    return primes

def criar_chaves(primes):
    bottom_threshold = 1000

    p = primes[random.randint(bottom_threshold, len(primes)-1)]
    q = primes[random.randint(bottom_threshold, len(primes)-1)]

    n = p * q
    phi = (p - 1) * (q - 1)

    e = random.randint(2, phi-1)

    e_is_valid = False
    while not e_is_valid:
        gcd1 = gcd(e, phi)
        if gcd1 == 1:
            e_is_valid = True
        else:
            e = random.randint(2, phi)

    d = modular_inverse(e, phi)

    return(e, d, n)

def encrypt(c, e, n):
    c_toint = 0

    # c_toint = int(c)

    for char in c:
        c_toint *= 1000
        c_toint += ord(char)

    cypher = pow(c_toint, e, n)
    return cypher

def decrypt(c, d, n):
    original_text_integer = pow(int(c), d, n)

    cypher = str(original_text_integer)

    c_tostr = ""
    counter = 0

    if len(cypher) % 3 == 1:
        cypher = "00" + cypher
    elif len(cypher) % 3 == 2:
        cypher = "0" + cypher

    for i in range(0, len(cypher), 3):
        current_letter = cypher[i] + cypher[i+1] + cypher[i+2]
        c_tostr += chr(int(current_letter))

    return c_tostr

def egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)

def modular_inverse(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        return None
    else:
        return x % m

def main():
    primes = crivo(100000000)
    while(True):
        print("Escolha a opção desejada:")
        print("1: Criar par de chaves (N aleatório)")
        print("2: Encriptar com chaves do usuário")
        print("3: Decriptar com chaves do usuário")

        escolha = input()

        try:
            escolha = int(escolha)
        except ValueError:
            print("Escolha deve ser um número válido")
            continue

        if escolha < 1 or escolha > 3:
            print("Escolha deve ser um número válido")
            continue

        if escolha == 1:
            chaves = criar_chaves(primes)

            output = f"Chave pública: \n{chaves[0]} {chaves[2]}"
            output += f"\nChave privada: \n{chaves[1]} {chaves[2]}"

            print(output)
        if escolha == 2:
            keys = input("Digite as chaves pública e N separados por espaço: ").split()

            try:
                keys[0] = int(keys[0])
                keys[1] = int(keys[1])
            except RuntimeError:
                print("Digite novamente")
                continue

            text = input("Digite o texto para encriptar: ")

            print(encrypt(text, keys[0], keys[1]))
        if escolha == 3:
            keys = input("Digite as chaves privada e N separados por espaço: ").split()

            try:
                keys[0] = int(keys[0])
                keys[1] = int(keys[1])
            except RuntimeError:
                print("Digite novamente")
                continue

            text = input("Digite o texto para decriptar: ")

            print(decrypt(text, keys[0], keys[1]))

main() 

def test():
    primes = crivo(100000000)
    chaves = criar_chaves(primes)
    code = "minec"

    test1 = decrypt(encrypt(code, chaves[0], chaves[2]), chaves[1], chaves[2])

    print(test1 == code)

# test()
