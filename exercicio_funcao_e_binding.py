# Atividade 5 do módulo 2 — função com dois argumentos (binding)


# A função recebe um número e um texto e imprime os dois
def imprimir_dados(numero, texto):
    print("Dentro da função:")
    print("Número vinculado ao parâmetro 'numero':", numero)
    print("Texto vinculado ao parâmetro 'texto':", texto)


# Valores que serão passados para a função
numero_exemplo = 42
texto_exemplo = "Python é incrível!"

# Antes da chamada, os valores estão nas variáveis de fora
print("Fora da função:")
print("Número antes da chamada da função:", numero_exemplo)
print("Texto antes da chamada da função:", texto_exemplo)

# Na chamada, os valores ficam vinculados (binding) aos parâmetros
imprimir_dados(numero_exemplo, texto_exemplo)

# Depois da chamada, as variáveis de fora continuam com o mesmo valor
print("Fora da função após a chamada:")
print("Número após a chamada da função:", numero_exemplo)
print("Texto após a chamada da função:", texto_exemplo)
