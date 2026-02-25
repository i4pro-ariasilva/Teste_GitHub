def verificar(texto):
    texto = texto.strip()
    if texto == "":
        return "Texto vazio"
    
    colchetes = {'{': '}', '(': ')', '[': ']'}
    pilha = [] 
    check = 0 

    for c in texto:
        if c in colchetes.keys():
            pilha.append(c)
        elif len(pilha) > 0 and c == colchetes[pilha[-1]]: 
            pilha.pop()
        else: 
            check = 1     
            break

    if check == 0 and len(pilha) == 0:
        return "Texto correto"
    else:
        return "Texto incorreto"
    
print (verificar("({[]})("))
print (verificar("({[})"))
print (verificar(")()[](){()}"))
print (verificar("(a)[]()[](){()}"))