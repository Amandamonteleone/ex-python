quantidade_normal = 0
soma_normal = 0
quantidade_febril = 0
soma_febril=0
quantidade_febre=0
soma_febre=0
quantidade_febrealta=0
soma_febrealta=0
resp= [quantidade_febrealta,quantidade_febre, quantidade_febril, quantidade_normal]
quantidade_pessoa=0
normal=0
febril=0
febre=0
febrealta=0
while True:
    temp = int(input("Qual sua temperatura atual ❓(Digite 000 para sair): "))
    if temp == 000:
        break
    else:      
        if temp <= 37.2:
            print("Sua temperatura está normal😉")
            quantidade_normal = quantidade_normal + 1
            soma_normal = soma_normal + temp

        elif temp >= 37.3 and temp <= 38:
            print("Você está em estado febril😥")
            quantidade_febril= quantidade_febril +1
            soma_febril=soma_febril + temp
                
        elif temp > 38 and temp <= 39:
            print("Você esta com febre 😓")
            quantidade_febre= quantidade_febre + 1
            soma_febre=soma_febre + temp

        elif temp > 39:
            print("Você está com febre alta, va para o medico")
            quantidade_febrealta=quantidade_febrealta+1
            soma_febrealta=soma_febrealta+ temp
        if quantidade_normal > 0:
            normal=soma_normal/quantidade_normal
        if quantidade_febril >0:
            febril= soma_febril/quantidade_febril
        if quantidade_febre >0:
            febre= soma_febre/quantidade_febre
        if quantidade_febrealta >0:
            febrealta= soma_febrealta/quantidade_febrealta    

print(f"Quantidades de pessoas com temperatura normal: {quantidade_normal} e a media é de: {normal}")
print(f"Quantidade de pessoas que estão febril: {quantidade_febril} e a media é de: {febril}")
print(f"Quantidades de pessoas com febre: {quantidade_febre} e a media é de: {febre}")
print(f"Quantidades de pessoas com febre alta: {quantidade_febrealta}e a media é de: {febrealta} ")                  
