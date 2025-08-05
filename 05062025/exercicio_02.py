print("Vamos ver quantas vogais tem em uma frase?")
frases=input("Digite uma frase☺️ : ").lower()
number= 0
for le in frases:
    if le in "aeiou":
        number+=1
print(f"Sua frase tem {number} vogais")