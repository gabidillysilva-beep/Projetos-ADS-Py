# Atividade 4 do módulo 3 — conversão de tipos de dados

# Solicita um número inteiro e já converte o texto digitado para int
numero_inteiro = int(input("Digite um número inteiro: "))

# Solicita um número com parte decimal e converte para float
# Atenção: em Python o separador decimal é o ponto (exemplo: 3.14)
numero_flutuante = float(input("Digite um número de ponto flutuante: "))

# Solicita o valor booleano como texto (True ou False)
texto_booleano = input("Digite um valor booleano (True ou False): ")

# Converte o texto para bool: só vira True se a pessoa digitar "true"
# (o lower() deixa tudo em minúsculas, então True, TRUE e true funcionam)
valor_booleano = texto_booleano.strip().lower() == "true"

# Exibe os valores convertidos, mostrando o tipo de cada um
print("\nValores convertidos:")
print(f"- Número inteiro: {numero_inteiro} (tipo: {type(numero_inteiro).__name__})")
print(f"- Número de ponto flutuante: {numero_flutuante} (tipo: {type(numero_flutuante).__name__})")
print(f"- Valor booleano: {valor_booleano} (tipo: {type(valor_booleano).__name__})")
