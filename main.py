agenda = {}

agenda["Ana"] = "51 999999-1111"
agenda["Bruno"] = "51 111111-1111"
agenda["Carla"] = "51 999999-9999"

print("Telefone de Ana:", agenda["Ana"])
print("Telefone de Diego:", agenda.get("Diego", "Não cadastrado"))

agenda["Bruno"] = "51 96666-4444"

del agenda["Carla"]

print("\n===== AGENDA =====")
for nome, telefone in agenda.items():
    print(f"{nome}: {telefone}")

print(f"\nTotal de contatos: {len(agenda)}")

if "Ana" in agenda:
    print("Ana está na agenda.")