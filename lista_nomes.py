# Array com nomes de colegas da turma
nomes = ["Ana Silva", "Carlos Santos", "Maria Costa", "Pedro Oliveira", "Julia Ferreira"]

# Mostrando o primeiro elemento do array (índice 0)
print("Primeiro elemento:", nomes[0])

# Mostrando o terceiro elemento do array (índice 2)
print("Terceiro elemento:", nomes[2])

# Mostrando o último elemento do array (índice -1)
print("Último elemento:", nomes[-1])

# Desafio extra: Verificando se "Carla" está no array
print("\n--- Verificação do nome Carla ---")
if "Carla" in nomes:
    print("Carla está na lista!")
else:
    print("Carla não foi encontrada na lista.")

# Mostrando todos os elementos do array para referência
print("\n--- Lista completa ---")
for i, nome in enumerate(nomes):
    print(f"Posição {i}: {nome}")
