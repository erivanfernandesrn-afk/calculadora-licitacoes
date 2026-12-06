import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Calculadora de Propostas — Licitações",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Calculadora de Propostas para Licitações")
st.markdown("Sistema completo de gestão de custos, logística, equipe e geração de propostas.")

st.sidebar.title("Navegação")
pagina = st.sidebar.radio("Selecione o Módulo:", [
    "1. Calculadora Geral de Propostas",
    "2. Custos Previstos",
    "3. Cálculo do Combustível",
    "4. Carga Horária e Dias"
])

# Estados iniciais baseados na planilha original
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

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


def calc_combustivel():
    litros = st.session_state.km_total / st.session_state.consumo_medio if st.session_state.consumo_medio > 0 else 0.0
    sem_reserva = litros * st.session_state.preco_gasolina
    reserva = sem_reserva * (st.session_state.reserva_pct / 100.0)
    total = sem_reserva + reserva
    custo_km = total / st.session_state.km_total if st.session_state.km_total > 0 else 0.0
    return litros, sem_reserva, reserva, total, custo_km


def calc_custos_previstos(custo_combustivel):
    itens = [
        {"Descrição": "Entrevistadores", "Valor Unitário (R$)": st.session_state.entrevistadores, "Qtd / Entrevistas": st.session_state.entrevistas_totais, "Valor Total (R$)": st.session_state.entrevistadores * st.session_state.entrevistas_totais},
        {"Descrição": "Supervisor de campo", "Valor Unitário (R$)": None, "Qtd / Entrevistas": None, "Valor Total (R$)": st.session_state.supervisor_custo},
        {"Descrição": "Encarregado de equipe", "Valor Unitário (R$)": st.session_state.encarregados, "Qtd / Entrevistas": st.session_state.entrevistas_totais, "Valor Total (R$)": st.session_state.encarregados * st.session_state.entrevistas_totais},
        {"Descrição": "Coordenador de campo", "Valor Unitário (R$)": st.session_state.coordenadores, "Qtd / Entrevistas": st.session_state.entrevistas_totais, "Valor Total (R$)": st.session_state.coordenadores * st.session_state.entrevistas_totais},
        {"Descrição": "Almoço", "Valor Unitário (R$)": st.session_state.almoco_unit, "Qtd / Entrevistas": st.session_state.almoco_dias, "Valor Total (R$)": st.session_state.almoco_unit * st.session_state.almoco_dias},
        {"Descrição": "Locação de veículo/dia", "Valor Unitário (R$)": st.session_state.locacao_unit, "Qtd / Entrevistas": st.session_state.locacao_dias, "Valor Total (R$)": st.session_state.locacao_unit * st.session_state.locacao_dias},
        {"Descrição": "Combustível", "Valor Unitário (R$)": None, "Qtd / Entrevistas": None, "Valor Total (R$)": custo_combustivel},
        {"Descrição": "Hospedagem", "Valor Unitário (R$)": None, "Qtd / Entrevistas": None, "Valor Total (R$)": st.session_state.hospedagem},
        {"Descrição": "Impressão e encadernação", "Valor Unitário (R$)": None, "Qtd / Entrevistas": None, "Valor Total (R$)": st.session_state.impressao},
        {"Descrição": "Internet/créditos", "Valor Unitário (R$)": st.session_state.internet_unit, "Qtd / Entrevistas": st.session_state.internet_dias, "Valor Total (R$)": st.session_state.internet_unit * st.session_state.internet_dias},
    ]
    df = pd.DataFrame(itens)
    total = float(df["Valor Total (R$)"].sum())
    return df, total


_, _, _, custo_comb_atual, _ = calc_combustivel()
df_custos_atual, total_execucao_atual = calc_custos_previstos(custo_comb_atual)

if pagina == "3. Cálculo do Combustível":
    st.header("⛽ Cálculo do Combustível")
    col1, col2 = st.columns(2)
    with col1:
        st.session_state.km_total = st.number_input("Quilometragem total prevista (km)", value=float(st.session_state.km_total), step=100.0)
        st.session_state.consumo_medio = st.number_input("Consumo médio do veículo (km/litro)", value=float(st.session_state.consumo_medio), step=0.5)
    with col2:
        st.session_state.preco_gasolina = st.number_input("Preço da gasolina (R$/litro)", value=float(st.session_state.preco_gasolina), step=0.10)
        st.session_state.reserva_pct = st.number_input("Reserva de segurança (%)", value=float(st.session_state.reserva_pct), step=1.0)

    litros, sem_reserva, reserva, total, custo_km = calc_combustivel()
    st.markdown("---")
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Litros necessários", f"{litros:,.2f} L")
    c2.metric("Custo sem reserva", f"R$ {sem_reserva:,.2f}")
    c3.metric("Valor da reserva", f"R$ {reserva:,.2f}")
    c4.metric("Custo total estimado", f"R$ {total:,.2f}")
    c5.metric("Custo médio por km", f"R$ {custo_km:,.3f}")

elif pagina == "4. Carga Horária e Dias":
    st.header("⏱️ Previsão de Carga Horária e Dias de Execução")
    col1, col2 = st.columns(2)
    with col1:
        st.session_state.qtd_entrevistadores_dia = st.number_input("Quantidade de entrevistadores", value=int(st.session_state.qtd_entrevistadores_dia), step=1)
        st.session_state.entrevistas_dia = st.number_input("Quantidade total de entrevistas no dia", value=int(st.session_state.entrevistas_dia), step=10)
        st.session_state.tempo_minutos = st.number_input("Tempo médio por entrevista (minutos)", value=int(st.session_state.tempo_minutos), step=1)
    with col2:
        st.session_state.horas_util_dia = st.number_input("Horas úteis disponíveis por entrevistador", value=float(st.session_state.horas_util_dia), step=0.5)
        st.session_state.entrevistas_totais = st.number_input("Quantidade de entrevistas desejadas", value=int(st.session_state.entrevistas_totais), step=50)

    tempo_total = (st.session_state.entrevistas_dia * st.session_state.tempo_minutos) / 60.0
    horas_entrevistador = tempo_total / st.session_state.qtd_entrevistadores_dia if st.session_state.qtd_entrevistadores_dia > 0 else 0.0
    entrev_entrevistador = st.session_state.entrevistas_dia / st.session_state.qtd_entrevistadores_dia if st.session_state.qtd_entrevistadores_dia > 0 else 0.0
    capacidade_diaria = (st.session_state.qtd_entrevistadores_dia * st.session_state.horas_util_dia * 60.0) / st.session_state.tempo_minutos if st.session_state.tempo_minutos > 0 else 0.0
    horas_excedentes = max(0.0, horas_entrevistador - st.session_state.horas_util_dia)
    dias_necessarios = st.session_state.entrevistas_totais / capacidade_diaria if capacidade_diaria > 0 else 0.0

    st.markdown("---")
    r1, r2, r3 = st.columns(3)
    r1.metric("Tempo total da equipe", f"{tempo_total:.2f} hrs-equipe")
    r2.metric("Horas por entrevistador", f"{horas_entrevistador:.2f} hrs")
    r3.metric("Entrevistas por entrevistador", f"{entrev_entrevistador:.1f}")

    r4, r5, r6 = st.columns(3)
    r4.metric("Capacidade diária da equipe", f"{capacidade_diaria:.0f} entrevistas")
    r5.metric("Horas excedentes", f"{horas_excedentes:.2f} hrs")
    r6.metric("Dias necessários para a meta", f"{dias_necessarios:.2f} dias")

elif pagina == "2. Custos Previstos":
    st.header("📋 Custos Previstos")
    col1, col2 = st.columns(2)
    with col1:
        st.session_state.entrevistadores = st.number_input("Entrevistadores — Valor unitário (R$)", value=float(st.session_state.entrevistadores))
        st.session_state.supervisor_custo = st.number_input("Supervisor de campo (R$)", value=float(st.session_state.supervisor_custo))
        st.session_state.encarregados = st.number_input("Encarregado de equipe — Valor unitário (R$)", value=float(st.session_state.encarregados))
        st.session_state.coordenadores = st.number_input("Coordenador de campo — Valor unitário (R$)", value=float(st.session_state.coordenadores))
        st.session_state.almoco_unit = st.number_input("Almoço — Valor unitário (R$)", value=float(st.session_state.almoco_unit))
        st.session_state.almoco_dias = st.number_input("Almoço — Dias/Qtd", value=int(st.session_state.almoco_dias))
    with col2:
        st.session_state.locacao_unit = st.number_input("Locação de veículo/dia (R$)", value=float(st.session_state.locacao_unit))
        st.session_state.locacao_dias = st.number_input("Locação de veículo — Dias", value=int(st.session_state.locacao_dias))
        st.session_state.hospedagem = st.number_input("Hospedagem (R$)", value=float(st.session_state.hospedagem))
        st.session_state.impressao = st.number_input("Impressão e encadernação (R$)", value=float(st.session_state.impressao))
        st.session_state.internet_unit = st.number_input("Internet/créditos — Valor unitário (R$)", value=float(st.session_state.internet_unit))
        st.session_state.internet_dias = st.number_input("Internet/créditos — Qtd", value=int(st.session_state.internet_dias))

    _, _, _, custo_comb_novo, _ = calc_combustivel()
    df_c, total_c = calc_custos_previstos(custo_comb_novo)
    st.markdown("---")
    st.table(df_c)
    st.success(f"### TOTAL DE CUSTOS PREVISTOS: R$ {total_c:,.2f}")

else:
    st.header("🎯 Calculadora Geral de Propostas")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Dados de Entrada")
        custo_exec = st.number_input("Custos da execução (R$)", value=float(total_execucao_atual))
        st.session_state.aliquota_imposto = st.number_input("Alíquota efetiva estimada de tributos (%)", value=float(st.session_state.aliquota_imposto), step=0.5)
        st.session_state.margem_minima = st.number_input("Margem mínima de lucro desejada (%)", value=float(st.session_state.margem_minima), step=5.0)
        st.session_state.aliquota_bruna = st.number_input("Retenção / Percentual sobre líquido parcial (%)", value=float(st.session_state.aliquota_bruna), step=0.5)

    custos_mais_impostos = custo_exec * (1.0 + st.session_state.aliquota_imposto / 100.0)
    proposta_sugerida = custos_mais_impostos * 1.65
    limite_minimo = custos_mais_impostos * (1.0 + st.session_state.margem_minima / 100.0)
    margem_lucro = limite_minimo - custos_mais_impostos
    liquido_parcial = margem_lucro
    valor_bruna = liquido_parcial * (st.session_state.aliquota_bruna / 100.0)
    lucro_final = liquido_parcial - valor_bruna

    with col2:
        st.subheader("Sugestão da Proposta")
        st.metric("Custo da execução", f"R$ {custo_exec:,.2f}")
        st.metric("Execução + impostos", f"R$ {custos_mais_impostos:,.2f}")
        st.metric("Valor da Proposta (Custos + tributos + 65%)", f"R$ {proposta_sugerida:,.2f}")

    st.markdown("---")
    st.subheader("Indicadores para Preencher a Proposta")
    i1, i2, i3, i4 = st.columns(4)
    i1.metric("Custo (c/ impostos)", f"R$ {custos_mais_impostos:,.2f}")
    i2.metric("Limite mínimo", f"R$ {limite_minimo:,.2f}")
    i3.metric("Margem de lucro", f"R$ {margem_lucro:,.2f}")
    i4.metric("Lucro final", f"R$ {lucro_final:,.2f}")

    df_res = pd.DataFrame([
        {"Indicador": "LÍQUIDO PARCIAL", "Valor (R$)": liquido_parcial},
        {"Indicador": "VALOR BRUNA", "Valor (R$)": valor_bruna},
        {"Indicador": "LUCRO", "Valor (R$)": lucro_final},
    ])
    st.table(df_res)
