defaults = {
    "entrevistadores": 5.0,
    "entrevistas_totais": 5390,
    "supervisor_custo": 1044.37,
    "encarregados": 1.0,
    "coordenadores": 1.0,
    "almoco_unit": 30.0,
    "almoco_dias": 35,
    "locacao_unit": 120.0,
    "locacao_dias": 35,
    "hospedagem": 0.0,
    "impressao": 2000.0,
    "internet_unit": 30.0,
    "internet_dias": 8,
    "km_total": 5500.0,
    "consumo_medio": 10.0,
    "preco_gasolina": 7.50,
    "reserva_pct": 10.0,
    "qtd_entrevistadores_dia": 8,
    "entrevistas_dia": 160,
    "tempo_minutos": 15,
    "horas_util_dia": 5.0,
    "aliquota_imposto": 8.0,
    "margem_minima": 45.0,
    "aliquota_bruna": 7.0,
}

# Combustivel
litros = defaults["km_total"] / defaults["consumo_medio"]
sem_reserva = litros * defaults["preco_gasolina"]
reserva = sem_reserva * (defaults["reserva_pct"] / 100.0)
custo_comb = sem_reserva + reserva
custo_km = custo_comb / defaults["km_total"]

# Custos previstos
itens = [
    ("Entrevistadores", defaults["entrevistadores"] * defaults["entrevistas_totais"]),
    ("Supervisor de campo", defaults["supervisor_custo"]),
    ("Encarregado de equipe", defaults["encarregados"] * defaults["entrevistas_totais"]),
    ("Coordenador de campo", defaults["coordenadores"] * defaults["entrevistas_totais"]),
    ("Almoço", defaults["almoco_unit"] * defaults["almoco_dias"]),
    ("Locação de veículo/dia", defaults["locacao_unit"] * defaults["locacao_dias"]),
    ("Combustível", custo_comb),
    ("Hospedagem", defaults["hospedagem"]),
    ("Impressão e encadernação", defaults["impressao"]),
    ("Internet/créditos", defaults["internet_unit"] * defaults["internet_dias"]),
]
total_exec = sum(v for _, v in itens)

# Carga horaria e dias
tempo_total = (defaults["entrevistas_dia"] * defaults["tempo_minutos"]) / 60.0
horas_entrevistador = tempo_total / defaults["qtd_entrevistadores_dia"]
entrev_entrevistador = defaults["entrevistas_dia"] / defaults["qtd_entrevistadores_dia"]
capacidade_diaria = (defaults["qtd_entrevistadores_dia"] * defaults["horas_util_dia"] * 60.0) / defaults["tempo_minutos"]
horas_excedentes = max(0.0, horas_entrevistador - defaults["horas_util_dia"])
dias_necessarios = defaults["entrevistas_totais"] / capacidade_diaria

# Proposta
custos_mais_impostos = total_exec * (1.0 + defaults["aliquota_imposto"] / 100.0)
proposta_sugerida = custos_mais_impostos * 1.65
limite_minimo = custos_mais_impostos * (1.0 + defaults["margem_minima"] / 100.0)
margem_lucro = limite_minimo - custos_mais_impostos
liquido_parcial = margem_lucro
valor_bruna = liquido_parcial * (defaults["aliquota_bruna"] / 100.0)
lucro_final = liquido_parcial - valor_bruna

print("COMBUSTIVEL:")
print(f"Litros: {litros:.2f}, Sem reserva: {sem_reserva:.2f}, Reserva: {reserva:.2f}, Total: {custo_comb:.2f}, Custo/km: {custo_km:.2f}")
print("\nITENS DE CUSTO:")
for k, v in itens:
    print(f"  {k}: {v:.2f}")
print(f"TOTAL EXECUCAO: {total_exec:.2f}")
print("\nCARGA HORARIA:")
print(f"Tempo total equipe: {tempo_total:.2f}, Horas/entrev: {horas_entrevistador:.2f}, Entrev/entrev: {entrev_entrevistador:.2f}, Cap diaria: {capacidade_diaria:.2f}, Horas exc: {horas_excedentes:.2f}, Dias necessarios: {dias_necessarios:.2f}")
print("\nPROPOSTA:")
print(f"Custos + impostos: {custos_mais_impostos:.2f}")
print(f"Proposta sugerida (1.65x): {proposta_sugerida:.2f}")
print(f"Limite minimo (45%): {limite_minimo:.2f}")
print(f"Margem lucro / Liquido parcial: {margem_lucro:.2f}")
print(f"Valor Bruna (7%): {valor_bruna:.2f}")
print(f"Lucro final: {lucro_final:.2f}")
