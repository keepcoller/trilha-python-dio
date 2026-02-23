# Dicionário para agrupar participantes por tema
eventos = {}

# Entrada do número de participantes
n = int(input().strip())


# crie um loop um dicionario qpara armazenar o participante e o tema         
for _ in range(n):
    linha = input().strip()
    participante, tema = linha.split(", ")
    
    if tema not in eventos:
        eventos[tema] = []
    eventos[tema].append(participante)

# # Exibe os grupos organizados
for tema, participante in eventos.items():
    print(f"{tema}: {', '.join(participante)}")    
    
#     if tema not in eventos:
#         eventos[tema] = []
#     eventos[tema].append(participante)

# # Exibe os grupos organizados
# for tema, participantes in eventos.items():
#     print(f"{tema}: {', '.join(participantes)}")