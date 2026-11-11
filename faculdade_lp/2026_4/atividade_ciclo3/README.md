# Atividade Ciclo 3 - Calculadora de IMC

Aplicação desktop com interface gráfica que calcula o Índice de Massa Corporal (IMC) de um paciente e exibe a classificação correspondente, desenvolvida como parte da disciplina de Linguagem de Programação.

![Tela da Calculadora de IMC](tela.png)

## Ambiente de Desenvolvimento
* **IDE:** PyCharm
* **Versão do Python:** 3.7
* **Biblioteca:** Tkinter (já incluída no Python)

## Relação de Arquivos

* **`calculadora_IMC.py`:** Tela com campos de nome, endereço, altura (cm) e peso (kg). Calcula o IMC pela fórmula `peso / altura²` e classifica o resultado:

| Resultado | Situação |
|---|---|
| Abaixo de 17 | Muito abaixo do peso |
| 17 a 18,49 | Abaixo do peso |
| 18,50 a 24,99 | Peso normal |
| 25 a 29,99 | Acima do peso |
| 30 a 34,99 | Obesidade I |
| 35 a 39,99 | Obesidade II (severa) |
| Acima de 40 | Obesidade III (mórbida) |

## Como Executar
1. Certifique-se de que o PyCharm está configurado para utilizar o interpretador **Python 3.7** (`Settings` > `Python Interpreter`).
2. Clique com o botão direito sobre `calculadora_IMC.py` e selecione **`Run 'calculadora_IMC'`**.
3. Informe a altura em **centímetros** (ex.: `154`) e o peso em **kg**, depois clique em **Calcular**.