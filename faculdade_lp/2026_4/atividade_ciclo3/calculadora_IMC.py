import tkinter as tk
from tkinter import messagebox

COR_FUNDO = "#ebebeb"
FONTE = ("Arial", 14)
FONTE_RODAPE = ("Georgia", 13, "italic")


def classificar(imc):

    if imc < 17:
        return "Muito abaixo do peso"
    elif imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Acima do peso"
    elif imc < 35:
        return "Obesidade I"
    elif imc < 40:
        return "Obesidade II (severa)"
    else:
        return "Obesidade III (mórbida)"


def calcular():
    nome = entry_nome.get().strip()
    try:

        altura_cm = float(entry_altura.get().replace(",", "."))
        peso = float(entry_peso.get().replace(",", "."))
    except ValueError:
        messagebox.showwarning("Atenção", "Informe altura e peso com valores numéricos.")
        return

    if altura_cm <= 0 or peso <= 0:
        messagebox.showwarning("Atenção", "Altura e peso devem ser maiores que zero.")
        return

    if not 50 <= altura_cm <= 250:
        messagebox.showwarning(
            "Atenção",
            "A altura deve ser informada em centímetros (ex.: 154), não em metros.",
        )
        return

    altura_m = altura_cm / 100
    imc = peso / (altura_m * altura_m)
    imc = round(imc, 2)
    situacao = classificar(imc)

    if nome != "":
        texto = "Paciente: " + nome + "\n\n"
    else:
        texto = ""

    texto = texto + "IMC: " + str(imc) + "\n\n"
    texto = texto + situacao
    lbl_resultado.config(text=texto)


def reiniciar():
    for entry in (entry_nome, entry_endereco, entry_altura, entry_peso):
        entry.delete(0, tk.END)
    lbl_resultado.config(text="Resultado")
    entry_nome.focus()


def sair():
    janela.destroy()


# Configuração da Janela
janela = tk.Tk()
janela.title("Cálculo do IMC - indice de Massa Corporal")
janela.geometry("1200x590")
janela.configure(bg=COR_FUNDO)
janela.resizable(False, False)

# Configuração dos Campos
X_LABEL = 30
X_ENTRY = 235
LARG_LABEL = 200
LARG_ENTRY = 585
ALTURA_LINHA = 36
Y_INICIAL = 72
ESPACO = 68

campos = [
    ("Nome do Paciente :", "entry_nome"),
    ("Endereço Completo:", "entry_endereco"),
    ("Altura (cm) :", "entry_altura"),
    ("Peso (kg):", "entry_peso"),
]

entradas = {}
for i, (texto, nome_var) in enumerate(campos):
    y = Y_INICIAL + i * ESPACO
    tk.Label(janela, text=texto, font=FONTE, bg=COR_FUNDO, anchor="w").place(
        x=X_LABEL, y=y, width=LARG_LABEL, height=ALTURA_LINHA)
    e = tk.Entry(janela, font=FONTE, relief="solid", bd=1)
    e.place(x=X_ENTRY, y=y, width=LARG_ENTRY, height=ALTURA_LINHA)
    entradas[nome_var] = e

entry_nome = entradas["entry_nome"]
entry_endereco = entradas["entry_endereco"]
entry_altura = entradas["entry_altura"]
entry_peso = entradas["entry_peso"]

# Estilização do Campo: Resultado
lbl_resultado = tk.Label(
    janela, text="Resultado", font=FONTE, bg=COR_FUNDO,
    relief="solid", bd=1, anchor="center", justify="center",
)
lbl_resultado.place(x=848, y=Y_INICIAL, width=339,
                    height=3 * ESPACO + ALTURA_LINHA)

# Estilização dos Botões
estilo_botao = dict(font=FONTE, bg=COR_FUNDO, relief="solid", bd=1,
                    activebackground="#dcdcdc")

tk.Button(janela, text="Calcular", command=calcular, **estilo_botao).place(
    x=34, y=364, width=239, height=58)
tk.Button(janela, text="Reiniciar", command=reiniciar, **estilo_botao).place(
    x=306, y=362, width=248, height=62)
tk.Button(janela, text="Sair", command=sair, **estilo_botao).place(
    x=920, y=364, width=242, height=62)

#  Rodapé
tk.Label(
    janela,
    text="Desenvolvido por: Ana Cibele Evangelista Gomes\nData: 11/2026",
    font=FONTE_RODAPE, bg=COR_FUNDO, justify="left", anchor="w",
).place(x=40, y=510)

entry_nome.focus()
janela.mainloop()