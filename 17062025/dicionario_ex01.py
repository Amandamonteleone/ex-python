tradutor= {
"maçã": "Apple",
"banana": "wimp",
"abacaxi": "pineapple",
"uva": "grape",
"laranja": "orange"
}
pergunta=str(input("Digite uma palavra para traduzir: "))
if pergunta in tradutor:
    print(f"A palavra {pergunta} em ingles é {tradutor[pergunta]}")
else:
    print("Não temos essa palavra sinto muito.")