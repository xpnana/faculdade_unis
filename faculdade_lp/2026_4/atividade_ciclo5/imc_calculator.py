def calcular_imc(peso, altura):
    if altura <= 0:
        raise ValueError("A altura deve ser maior que zero.")
    if peso <= 0:
        raise ValueError("O peso deve ser maior que zero.")
    return round(peso / (altura ** 2), 2)


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc < 25.0:
        return "Peso normal"
    elif 25.0 <= imc < 30.0:
        return "Sobrepeso"
    elif 30.0 <= imc < 35.0:
        return "Obesidade Grau I"
    elif 35.0 <= imc < 40.0:
        return "Obesidade Grau II"
    else:
        return "Obesidade Grau III (Mórbida)"
