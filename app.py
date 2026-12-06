import streamlit as st
import pandas as pd
import streamlit.components.v1 as components

# 1. Configuração da página
st.set_page_config(
    page_title="Calculadora de Propostas — Licitações",
    page_icon="📊",
    layout="wide"
)

# 2. Estilização CSS personalizada (Azul, Laranja e Branco)
st.markdown("""
    <style>
    /* Fundo da aplicação e da barra lateral */
    .stApp {
        background-color: #FFFFFF;
        color: #1E293B;
    }
    [data-testid="stSidebar"] {
        background-color: #F8FAFC;
        border-right: 2px solid #E2E8F0;
    }
    
    /* Títulos e Cabeçalhos (Azul Corporativo) */
    h1, h2, h3, .stSidebar h1 {
        color: #0F172A !important;
        font-weight: 700;
    }
    
    /* Destaque principal do Título */
    .stTitle {
        color: #1E40AF !important;
    }

    /* Botões principais (Laranja com efeito Hover) */
    div.stButton > button {
        background-color: #F97316 !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        border: none !important;
        font-weight: 600 !important;
        padding: 0.5rem 1rem !important;
        transition: background-color 0.3s ease;
    }
    div.stButton > button:hover {
        background-color: #EA580C !important;
        color: #FFFFFF !important;
    }

    /* Botão de Download em Laranja Secundário */
    div.stDownloadButton > button {
        background-color: #0284C7 !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        border: none !important;
        font-weight: 600 !important;
    }
    div.stDownloadButton > button:hover {
        background-color: #0369A1 !important;
    }

    /* Cards de Métricas (Fundo azul bem claro com borda laranja) */
    [data-testid="stMetric"] {
        background-color: #F0F9FF;
        border-left: 5px solid #F97316;
        padding: 12px;
        border-radius: 8px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    [data-testid="stMetricLabel"] {
        color: #475569 !important;
        font-size: 0.9rem !important;
    }
    [data-testid="stMetricValue"] {
        color: #0F172A !important;
        font-weight: 700 !important;
    }

    /* Tabelas */
    .stTable table {
        border-collapse: collapse;
        width: 100%;
    }
    .stTable th {
        background-color: #1E40AF !important;
        color: #FFFFFF !important;
        text-align: left;
    }
    .stTable td {
        background-color: #FFFFFF;
        color: #1E293B;
    }

    /* Estilo de Impressão */
    @media print {
        [data-testid="stSidebar"], header, footer, .stButton, .stDownloadButton {
            display: none !important;
        }
        .main .block-container {
            padding: 1rem !important;
            margin: 0 !important;
        }
    }
    </style>
""", unsafe_allow_html=True)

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
    c5.metric("Custo médio por km", formata_reais(custo_km))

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
    r1.metric("Tempo total da equipe", f"{tempo_total:.2f} hrs-equipe".replace(".", ","))
    r2.metric("Horas por entrevistador", f"{horas_entrevistador:.2f} hrs".replace(".", ","))
    r3.metric("Entrevistas por entrevistador", f"{entrev_entrevistador:.1f}".replace(".", ","))

    r4, r5, r6 = st.columns(3)
    r4.metric("Capacidade diária da equipe", f"{capacidade_diaria:.0f} entrevistas")
    r5.metric("Horas excedentes", f"{horas_excedentes:.2f} hrs".replace(".", ","))
    r6.metric("Dias necessários para a meta", f"{dias_necessarios:.2f} dias".replace(".", ","))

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
        st.session
