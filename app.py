import streamlit as st
import pandas as pd
import streamlit.components.v1 as components

# 1. Configuração da página
st.set_page_config(
    page_title="Calculadora de Propostas — Licitações",
    page_icon="📊",
    layout="wide"
)

# 2. Estilização CSS personalizada (Azul, Laranja e Branco com alto contraste)
CSS_STYLE = """
    <style>
    /* Fundo da aplicação e da barra lateral */
    .stApp {
        background-color: #FFFFFF;
        color: #0F172A;
    }
    [data-testid="stSidebar"] {
        background-color: #F8FAFC;
        border-right: 2px solid #E2E8F0;
    }
    
    /* Títulos e Cabeçalhos */
    h1, h2, h3, .stSidebar h1, .stSidebar h2, .stSidebar h3 {
        color: #0F172A !important;
        font-weight: 700;
    }
    
    /* Destaque principal do Título */
    .stTitle {
        color: #1E40AF !important;
    }

    /* BARRA LATERAL (MENU RADIO) */
    [data-testid="stSidebar"] div[data-testid="stRadio"] label {
        color: #0F172A !important;
        font-weight: 500 !important;
    }
    [data-testid="stSidebar"] div[data-testid="stRadio"] label p {
        color: #0F172A !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    [data-testid="stSidebar"] div[data-testid="stRadio"] > label {
        color: #0F172A !important;
        font-weight: 700 !important;
    }

    /* RÓTULOS E ETIQUETAS DOS INPUTS */
    label, [data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p, label p, span {
        color: #0F172A !important;
        font-weight: 600 !important;
    }

    /* CAIXAS DE ENTRADA (INPUTS NUMÉRICOS E TEXTO) */
    div[data-baseweb="input"] input, div[data-baseweb="input"] {
        color: #FFFFFF !important;
        background-color: #1E293B !important;
        -webkit-text-fill-color: #FFFFFF !important;
        border-radius: 6px !important;
    }

    /* BOTÕES + E - DOS INPUTS NUMÉRICOS */
    button[aria-label="Decrease value"], button[aria-label="Increase value"] {
        color: #FFFFFF !important;
        background-color: #334155 !important;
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

    /* Botão de Download */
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

    /* Cards de Métricas */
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
"""

st.markdown(CSS_STYLE, unsafe_allow_html=True)

st.title("📊 Calculadora de Propostas para Licitações")
st.markdown("Sistema completo de gestão de custos, logística, equipe e geração de propostas.")

# Inicializar o histórico na sessão se não existir
if "historico_propostas" not in st.session_state:
    st.session_state.historico_propostas = []

# Estados iniciais padrão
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

st.sidebar.title("Navegação")
pagina = st.sidebar.radio("Selecione o Módulo:", [
    "1. Calculadora Geral de Propostas",
    "2. Custos Previstos",
    "3. Cálculo do Combustível",
    "4. Carga Horária e Dias",
    "5. Histórico e Impressão"
])

# Função auxiliar para formatar em Reais (R$)
def formata_reais(valor):
    if valor is None:
        return "-"
    return "R$ {:,.2f}".format(valor).replace(",", "X").replace(".", ",").replace("X", ".")

def calc_combustivel():
    km = float(st.session_state.km_total)
    consumo = float(st.session_state.consumo_medio)
    preco = float(st.session_state.preco_gasolina)
    reserva_pct = float(st.session_state.reserva_pct)

    litros = km / consumo if consumo > 0 else 0.0
    sem_reserva = litros * preco
    reserva = sem_reserva * (reserva_pct / 100.0)
    total = sem_reserva + reserva
    custo_km = total / km if km > 0 else 0.0
    return litros, sem_reserva, reserva, total, custo_km

def calc_custos_previstos(custo_combustivel):
    itens = [
        {"Descrição": "Entrevistadores", "Valor Unitário (R$)": float(st.session_state.entrevistadores), "Qtd / Entrevistas": int(st.session_state.entrevistas_totais), "Valor Total (R$)": float(st.session_state.entrevistadores) * int(st.session_state.entrevistas_totais)},
        {"Descrição": "Supervisor de campo", "Valor Unitário (R$)": None, "Qtd / Entrevistas": None, "Valor Total (R$)": float(st.session_state.supervisor_custo)},
        {"Descrição": "Encarregado de equipe", "Valor Unitário (R$)": float(st.session_state.encarregados), "Qtd / Entrevistas": int(st.session_state.entrevistas_totais), "Valor Total (R$)": float(st.session_state.encarregados) * int(st.session_state.entrevistas_totais)},
        {"Descrição": "Coordenador de campo", "Valor Unitário (R$)": float(st.session_state.coordenadores), "Qtd / Entrevistas": int(st.session_state.entrevistas_totais), "Valor Total (R$)": float(st.session_state.coordenadores) * int(st.session_state.entrevistas_totais)},
        {"Descrição": "Almoço", "Valor Unitário (R$)": float(st.session_state.almoco_unit), "Qtd / Entrevistas": int(st.session_state.almoco_dias), "Valor Total (R$)": float(st.session_state.almoco_unit) * int(st.session_state.almoco_dias)},
        {"Descrição": "Locação de veículo/dia", "Valor Unitário (R$)": float(st.session_state.locacao_unit), "Qtd / Entrevistas": int(st.session_state.locacao_dias), "Valor Total (R$)": float(st.session_state.locacao_unit) * int(st.session_state.locacao_dias)},
        {"Descrição": "Combustível", "Valor Unitário (R$)": None, "Qtd / Entrevistas": None, "Valor Total (R$)": custo_combustivel},
        {"Descrição": "Hospedagem", "Valor Unitário (R$)": None, "Qtd / Entrevistas": None, "Valor Total (R$)": float(st.session_state.hospedagem)},
        {"Descrição": "Impressão e encadernação", "Valor Unitário (R$)": None, "Qtd / Entrevistas": None, "Valor Total (R$)": float(st.session_state.impressao)},
        {"Descrição": "Internet/créditos", "Valor Unitário (R$)": float(st.session_state.internet_unit), "Qtd / Entrevistas": int(st.session_state.internet_dias), "Valor Total (R$)": float(st.session_state.internet_unit) * int(st.session_state
