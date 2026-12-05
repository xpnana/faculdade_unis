# Calculadora de IMC com Persistência de Dados

Esta aplicação de terminal realiza o cálculo do Índice de Massa Corporal (IMC) e armazena o histórico de avaliações dos pacientes em um banco de dados relacional, desenvolvida como atividade prática da disciplina de Linguagem de Programação.

## Ambiente de Desenvolvimento
- **IDE:** PyCharm
- **Versão do Python:** 3.7+
- **Banco de Dados:** SQLite 3 (biblioteca nativa `sqlite3`)

## Estrutura do Projeto

- **`main.py`:** Interface de linha de comando (menu interativo) responsável pela entrada de dados, validação e exibição dos resultados.
- **`database.py`:** Camada de persistência encarregada de inicializar o banco de dados SQLite (`imc_pacientes.db`), inserir novos registros, consultar o histórico e excluir avaliações.
- **`imc_calculator.py`:** Módulo contendo a lógica de cálculo matemático do IMC e a classificação conforme os critérios da Organização Mundial da Saúde (OMS).

## Como Executar
1. Certifique-se de que o PyCharm está configurado para utilizar o interpretador **Python 3.7** ou superior (`Settings` > `Python Interpreter`).
2. Abra o arquivo **`main.py`**, clique com o botão direito sobre o editor e selecione **`Run 'main'`**.
3. Utilize as opções do menu no terminal para cadastrar pacientes, calcular o IMC e consultar os registros salvos.
