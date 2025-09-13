def invertText(anyString: str):
    return anyString[::-1]


def isPalindromo(anyString: str):
    return (anyString == invertText(anyString))

def countVowels(anyString: str):
    cont = 0
    vowels = {'a':0, 'e':0, 'i':0, 'o':0, 'u':0}
    for char in anyString:
        if(char in vowels):
            cont = cont + 1
    return cont
            
def fetchInvertStringAndContVowelsAndVerifyIsPalindromo(anyString: str):
    print(f'string inserida: {anyString}')
    print(f'string invertida: {invertText(anyString)}')
    print(f'eh palindromo: {isPalindromo(anyString)}')
    print(f'quantidade de vogais: {countVowels(anyString)}\n')

if(__name__ == '__main__'):
    string = 'thaua gabriel sousa e silva'
    fetchInvertStringAndContVowelsAndVerifyIsPalindromo(string)

    anotherString = 'maam'
    fetchInvertStringAndContVowelsAndVerifyIsPalindromo(anotherString)
