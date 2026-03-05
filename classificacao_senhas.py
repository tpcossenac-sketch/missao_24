senha = input("Digite uma senha: ")

pontos = 0

if len(senha) >= 8:
    pontos += 1
else:
    print("A sua senha deve ter pelo menos 8 caracteres.")

if "0" in senha or "1" in senha or "2" in senha or "3" in senha or "4" in senha or "5" in senha or "6" in senha or "7" in senha or "8" in senha or "9" in senha: 
    pontos += 1
else:
    print("A senha deve conter pelo menos 1 número.")

if senha != senha.lower():
    maiuscula = True
else:
    maiuscula = False

if senha != senha.upper():
    minuscula = True
else:
    minuscula = False

if maiuscula and minuscula:
    pontos += 1
else:
    print("A senha deve ter letras maiúsculas e minúsculas.")

if "!" in senha or "@" in senha or "#" in senha or "$" in senha or "%" in senha or "&" in senha or "*" in senha:
    pontos += 1
else:
    print("A senha deve conter pelo menos 1 caractere especial.")

if "123" in senha:
    print("Senha inválida! Não pode conter a sequência '123' na senha.")

if "  " in senha:
    print("Senha inválida! Não pode conter espaços na sua senha.")

if pontos <= 2:
        print("Classificação: Fraca")
elif pontos == 3:
        print("Classificação: Média")
else:
        print("Classificação: Forte")

print("Pontuação de segurança:", pontos)