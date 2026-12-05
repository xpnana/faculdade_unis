from database import (
    inicializar_banco,
    salvar_avaliacao,
    listar_avaliacoes,
    buscar_por_paciente,
    excluir_avaliacao,
)
from imc_calculator import calcular_imc, classificar_imc


def ler_float_positivo(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor <= 0:
                print("Erro: O valor deve ser maior que zero.")
                continue
            return valor
        except ValueError:
            print("Erro: Digite um número válido (ex: 70.5 ou 1.75).")


def exibir_registros(registros):
    if not registros:
        print("\nNenhum registro encontrado.")
        return

    print("\n" + "-" * 85)
    print(f"{'ID':<4} | {'Paciente':<20} | {'Peso':<8} | {'Altura':<8} | {'IMC':<6} | {'Classificação':<22} | {'Data'}")
    print("-" * 85)
    for reg in registros:
        reg_id, nome, peso, altura, imc, classificacao, data = reg
        print(f"{reg_id:<4} | {nome[:20]:<20} | {peso:<6.2f}kg | {altura:<6.2f}m | {imc:<6.2f} | {classificacao:<22} | {data}")
    print("-" * 85)


def cadastrar_novo_imc():
    print("\n--- Novo Cálculo de IMC ---")
    nome = input("Nome do paciente: ").strip()
    while not nome:
        print("Erro: O nome do paciente não pode ficar vazio.")
        nome = input("Nome do paciente: ").strip()

    peso = ler_float_positivo("Peso (kg): ")
    altura = ler_float_positivo("Altura (m): ")

    imc = calcular_imc(peso, altura)
    classificacao = classificar_imc(imc)

    registro_id = salvar_avaliacao(nome, peso, altura, imc, classificacao)
    print(f"\nResultado para {nome}:")
    print(f"IMC: {imc:.2f} | Classificação: {classificacao}")
    print(f"Registro salvo com sucesso no banco de dados (ID: {registro_id}).")


def menu():
    inicializar_banco()

    while True:
        print("\n=== SISTEMA DE CÁLCULO E HISTÓRICO DE IMC ===")
        print("1. Calcular e salvar novo IMC")
        print("2. Listar todas as avaliações salvas")
        print("3. Buscar avaliações por nome do paciente")
        print("4. Excluir um registro por ID")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_novo_imc()
        elif opcao == "2":
            registros = listar_avaliacoes()
            exibir_registros(registros)
        elif opcao == "3":
            termo = input("Digite o nome (ou parte do nome) do paciente: ").strip()
            registros = buscar_por_paciente(termo)
            exibir_registros(registros)
        elif opcao == "4":
            try:
                reg_id = int(input("Digite o ID do registro que deseja excluir: ").strip())
                if excluir_avaliacao(reg_id):
                    print(f"Registro ID {reg_id} excluído com sucesso.")
                else:
                    print(f"Nenhum registro encontrado com o ID {reg_id}.")
            except ValueError:
                print("Erro: O ID deve ser um número inteiro.")
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
