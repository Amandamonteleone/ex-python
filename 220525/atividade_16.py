opcao="editar"
match opcao:
    case "novo":
        print("criar novo arquivo")
    case "abir":
        print("Abrir arquivo existente")
    case "editar":
        print("Editar arquivo")
    case _:
        print("Opção invalida")        
    