import streamlit as st
import pandas as pd
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Calculadora de Propostas — Licitações",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Calculadora de Propostas para Licitações")
st.markdown("Sistema completo de gestão de custos, logística, equipe e geração de propostas.")

# Inicializar o histórico na sessão se não existir
if "historico_propostas" not in st.session_state:
    st.session_state.historico_propostas = []

st.sidebar.title("Navegação")
pagina = st.sidebar.radio("Selecione o Módulo:", [
    "1. Calculadora Geral de Propostas",
    "2. Custos Previstos",
    "3. Cálculo do Combustível",
    "4. Carga Horária e Dias",
    "5. Histórico e Impressão"
])

# Função auxiliar para formatar em Reais (R$) no padrão brasileiro
def formata_reais(valor):
    if valor is None:
        return "-"
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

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
    c1.metric("Litros necessários", f"{litros:,.2f} L".replace(".", ","))
    c2.metric("Custo sem reserva", formata_reais(sem_reserva))
    c3.metric("Valor da reserva", formata_reais(reserva))
    c4.metric("Custo total estimado", formata_reais(total))
    c5.metric("Custo médio por km", formata
