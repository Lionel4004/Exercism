def is_pangram(sentence):
    frase = sentence.lower()
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    for letra in alfabeto :
        if letra not in frase :
            return False
    return True
    