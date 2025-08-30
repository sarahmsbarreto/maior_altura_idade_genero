alturas = []
generos = []

for i in range(1, 16):
    print(f"\n--- Pessoa {i} ---")

    while True:
        try:
            altura = float(input("Digite a altura (em metros): "))
            if altura > 0:
                break
            else:
                print("Altura deve ser maior que 0.")
        except ValueError:
            print("Digite um valor numérico válido.")


    while True:
        genero = input("Digite o gênero (M para Masculino, F para Feminino): ").strip().upper()
        if genero in ["M", "F"]:
            break
        else:
            print("Entrada inválida. Digite 'M' ou 'F'.")

    alturas.append(altura)
    generos.append(genero)

maior_altura = max(alturas)
menor_altura = min(alturas)


alturas_masc = [alturas[i] for i in range(len(alturas)) if generos[i] == "M"]
media_masc = sum(alturas_masc) / len(alturas_masc) if alturas_masc else 0


num_mulheres = generos.count("F")


print("\n=== RESULTADOS ===")
print(f"Maior altura do grupo: {maior_altura:.2f} m")
print(f"Menor altura do grupo: {menor_altura:.2f} m")
if alturas_masc:
    print(f"Média de altura dos homens: {media_masc:.2f} m")
else:
    print("Não há homens no grupo.")
print(f"Número de mulheres: {num_mulheres}")
