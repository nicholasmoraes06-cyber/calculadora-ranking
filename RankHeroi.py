def CalcularSaldoVitorias (vitorias = 0, derrotas = 0):
    global saldo_vitorias
    saldo_vitorias = vitorias - derrotas
    MENSAGEM = f"O Herói tem de saldo de **{saldo_vitorias}** está no nível de **{classificacao}**"
    return saldo_vitorias and MENSAGEM

classificacao = "Nulo"
nivel = ["Ferro", "Bronze", "Prata", "Ouro", "Diamante", "Lendário", "Imortal"]
saldo_vitorias = 0

if classificacao:

    if saldo_vitorias < 10:
        classificacao = nivel[0]
    elif saldo_vitorias > 11 and saldo_vitorias < 20:
        classificacao = nivel[1]
    elif saldo_vitorias > 21 and saldo_vitorias < 50:
        classificacao = nivel[2]
    elif saldo_vitorias > 51 and saldo_vitorias < 80:
        classificacao = nivel[3]
    elif saldo_vitorias > 81 and saldo_vitorias < 90:
        classificacao = nivel[4]
    elif saldo_vitorias > 91 and saldo_vitorias < 100:
        classificacao = nivel[5]
    elif saldo_vitorias > 101:
        classificacao = nivel[6]
    else:
        print("Ocorreu um problema...")

print(CalcularSaldoVitorias(15, 5))
print(CalcularSaldoVitorias(250, 54))
