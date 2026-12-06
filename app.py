import streamlit as st
import pandas as pd
import streamlit.components.v1 as components

# 1. Configuração da página
st.set_page_config(
    page_title="Calculadora de Propostas — Licitações",
    page_icon="📊",
    layout="wide"
)

# 2. Estilização CSS personalizada (Azul, Laranja e Branco com alto contraste e correção de cores de fonte)
st.markdown("""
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

    /* RÓTULOS E ETIQUETAS (CORREÇÃO DE VISIBILIDADE DOS TEXTOS DOS INPUTS) */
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
        color: #475569
