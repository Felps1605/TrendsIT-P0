from client import request

print("-" * 16)
print("RESUMIDOR DE TEXTO")
print("-" * 16)
while 1:
    entrada = input("Insira sua entrada: ")
    if entrada == "":
        print("Entrada Vazia, insira novamente.")
    else: 
        break
prompt = "resuma esse texto:"
resposta = request(prompt, entrada, detalhes = False)

print("-" * 16)
print("RESUMO:")
print(resposta)

