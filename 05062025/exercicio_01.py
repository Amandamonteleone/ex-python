print("Olá, vamos fazer um teste 😊?")
letra=input("Digite uma letra:")
vogais=("a, e, i, o, u")
consoante=("b, c, d, f, g, h, j, k, l, m, n, p, q, r, s, t, v, w, x, y , z ")
if letra in vogais:
    print("Está letra é uma vogal!")
elif letra in consoante:
    print("Essa letra é consoante!")  
else:
    print("Isso é um simbolo!")

