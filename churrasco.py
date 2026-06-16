def organizar_churrasco():
    convidados = []
    print("--- Sistema de Planejamento de Churrasco ---")

    while True:
        nome = input("\nNome do convidado (ou 'sair' para encerrar): ").strip()
        if nome.lower() == 'sair':
            break

        try:
            idade = int(input(f"Idade de {nome}: "))
        except ValueError:
            print("Idade inválida. Por favor, digite um número.")
            continue

        veg_input = input(f"{nome} é vegetariano(a)? (S/N): ").strip().upper()
        eh_vegetariano = veg_input == 'S'

        # Aplicação das Regras de Negócio
        paga_alcool = idade >= 18
        tipo_comida = "Vegetariana" if eh_vegetariano else "Carne"

        # Criação do dicionário do convidado
        convidado = {
            "nome": nome,
            "idade": idade,
            "tipo_comida": tipo_comida,
            "consome_alcool": paga_alcool
        }

        # Armazenamento na lista
        convidados.append(convidado)
        print(f"{nome} adicionado(a) com sucesso!")

    # Geração do relatório final resumido
    print("\n" + "="*40)
    print("--- LISTA RESUMIDA DOS CONVIDADOS ---")
    print(f"Total de convidados: {len(convidados)}")
    print("="*40)

    for i, c in enumerate(convidados, 1):
        status_alcool = "Sim" if c['consome_alcool'] else "Não (Menor de idade)"
        print(f"{i}. {c['nome']} | Idade: {c['idade']} | Comida: {c['tipo_comida']} | Bebida Alcoólica: {status_alcool}")

    return convidados

# Executa o sistema
semente_dados = organizar_churrasco()