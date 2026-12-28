def is_isogram(phrase):
    frase = phrase.lower()
    vistas = []
    for letra in frase:
        if letra in vistas:
            return False
        if letra.isalpha():
            vistas.append(letra)
    return True        
                        
    