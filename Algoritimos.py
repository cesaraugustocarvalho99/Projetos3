# Inicialização dos contadores
excelente = 0
ruim = 0

print("--- Pesquisa de Satisfação: TudoWeb ---")

# Estrutura de repetição para 50 entrevistados
for i in range(1, 51):
    print(f"\nEntrevistado nº {i}:")
    
    # Coleta de dados básicos
    nome = input("Digite seu nome: ")
    idade = input("Digite sua idade: ")
    
    # Exibição do menu de opções
    print("Opinião sobre o atendimento:")
    print("1: EXCELENTE")
    print("2: BOM")
    print("3: RUIM")
    
    opiniao = input("Selecione uma opção (1, 2 ou 3): ")

    # Estrutura de decisão para verificar a opinião
    if opiniao == '1':
        excelente += 1
    elif opiniao == '3':
        ruim += 1
    # A opção 2 (BOM) não precisa de contador conforme o enunciado

# Exibição dos resultados finais
print("\n" + "="*30)
print("RESULTADO FINAL DA PESQUISA")
print("="*30)
print(f"Quantidade de respostas 'EXCELENTE': {excelente}")
print(f"Quantidade de respostas 'RUIM': {ruim}")
print(f"Total de pessoas entrevistadas: 50")