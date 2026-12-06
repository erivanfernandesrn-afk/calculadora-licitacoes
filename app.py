import streamlit as st
import pandas as pd

# 1. CONFIGURAÇÃO DA PÁGINA E TEMA ESCURO
st.set_page_config(
    page_title="Calculadora de Propostas — Licitações",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilização CSS para garantir o fundo preto e letras brancas
st.markdown(
    """
    <style>
    /* Fundo da aplicação e da barra lateral */
    .stApp, [data-testid="stSidebar"] {
        background-color: #0e1117 !important;
        color: #ffffff !important;
    }
    /* Estilo para textos e rótulos */
    h1, h2, h3, h4, h5, h6, p, label, span, div {
        color: #ffffff !important;
    }
    /* Caixas de entrada de número */
    div[data-baseweb="input"] {
        background-color: #161b22 !important;
        color: #ffffff !important;
    }
    input {
        color: #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 2. INICIALIZAÇÃO DO HISTÓRICO NA SESSÃO
if "historico" not in st.session_state:
    st.session_state.historico = []

# 3. BARRA LATERAL - MENU DE NAVEGAÇÃO
st.sidebar.title("Navegação")

modulo = st.sidebar.radio(
    "Selecione o Módulo:",
    [
        "1. Calculadora Geral de Propostas",
        "2. Custos Previstos",
        "3. Cálculo do Combustível",
        "4. Carga Horária e Dias",
        "5. Histórico e Impressão"  # <-- Menu adicionado
    ]
)

# Título Principal do Sistema
st.title("📊 Calculadora de Propostas para Licitações")
st.caption("Sistema completo de gestão de custos, logística, equipe e geração de propostas.")
st.markdown("---")

# 4. MÓDULO 1: CALCULADORA GERAL DE PROPOSTAS
if modulo == "1. Calculadora Geral de Propostas":
    st.header("🎯 Calculadora Geral de Propostas")
    
    col_input, col_sugestao = st.columns(2)
    
    with col_input:
        st.subheader("Dados de Entrada")
        custo_execucao = st.number_input(
            "Custos da execução (R$)", 
            value=50801.87, 
            step=100.0, 
            format="%.2f"
        )
        aliquota_impostos = st.number_input(
            "Alíquota efetiva estimada de tributos (%)", 
            value=8.00, 
            step=0.5, 
            format="%.2f"
        )
        margem_lucro = st.number_input(
            "Margem mínima de lucro desejada (%)", 
            value=45.00, 
            step=1.0, 
            format="%.2f"
        )
        retencao = st.number_input(
            "Retenção / Percentual sobre líquido parcial (%)", 
            value=7.00, 
            step=0.5, 
            format="%.2f"
        )

    # Cálculos da proposta
    execucao_com_impostos = custo_execucao * (1 + aliquota_impostos / 100)
    valor_proposta = execucao_com_impostos * (1 + margem_lucro / 100)
    liquido_parcial = valor_proposta - execucao_com_impostos
    valor_bruna = liquido_parcial * (retencao / 100)
    lucro_final = liquido_parcial - valor_bruna
    limite_minimo = execucao_com_impostos * 1.45

    with col_sugestao:
        st.subheader("Sugestão da Proposta")
        st.write(f"**Custo da execução:** R$ {custo_execucao:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
        st.write(f"**Execução + impostos:** R$ {execucao_com_impostos:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
        st.markdown(f"## Valor da Proposta: R$ {valor_proposta:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

    st.markdown("---")
    st.subheader("Indicadores para Preencher a Proposta")
    
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Custo (c/ impostos)", f"R$ {execucao_com_impostos:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    m2.metric("Limite mínimo", f"R$ {limite_minimo:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    m3.metric("Margem de lucro", f"R$ {liquido_parcial:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    m4.metric("Lucro final", f"R$ {lucro_final:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Tabela descritiva resumida
    df_resumo = pd.DataFrame({
        "Indicador": ["LÍQUIDO PARCIAL", "VALOR BRUNA", "LUCRO"],
        "Valor (R$)": [
            f"R$ {liquido_parcial:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            f"R$ {valor_bruna:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            f"R$ {lucro_final:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        ]
    })
    st.table(df_resumo)

    # Botão para salvar a proposta no histórico
    if st.button("💾 Salvar Proposta no Histórico", type="primary"):
        st.session_state.historico.append({
            "Custo Execução (R$)": f"R$ {custo_execucao:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            "Impostos (%)": f"{aliquota_impostos:.2f}%",
            "Margem (%)": f"{margem_lucro:.2f}%",
            "Valor Proposta (R$)": f"R$ {valor_proposta:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            "Lucro Final (R$)": f"R$ {lucro_final:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        })
        st.success("Proposta salva no histórico com sucesso! Acesse o menu '5. Histórico e Impressão' para visualizar ou imprimir.")

# 5. MÓDULOS SECUNDÁRIOS (RESERVADOS PARA EXPANSÃO)
elif modulo == "2. Custos Previstos":
    st.header("📋 Custos Previstos")
    st.info("Módulo de Custos Previstos em desenvolvimento.")

elif modulo == "3. Cálculo do Combustível":
    st.header("⛽ Cálculo do Combustível")
    st.info("Módulo de Cálculo do Combustível em desenvolvimento.")

elif modulo == "4. Carga Horária e Dias":
    st.header("⏱️ Carga Horária e Dias")
    st.info("Módulo de Carga Horária e Dias em desenvolvimento.")

# 6. MÓDULO 5: HISTÓRICO E IMPRESSÃO (NOVO)
elif modulo == "5. Histórico e Impressão":
    st.header("🖨️ Histórico de Propostas e Impressão")
    
    if not st.session_state.historico:
        st.info("Nenhuma proposta foi salva até o momento. Calcule uma proposta no Módulo 1 e clique em 'Salvar Proposta no Histórico'.")
    else:
        df_hist = pd.DataFrame(st.session_state.historico)
        
        st.subheader("Propostas Salvas")
        st.dataframe(df_hist, use_container_width=True)
        
        st.markdown("---")
        col_imp, col_limpar = st.columns([2, 1])
        
        with col_imp:
            # Botão em HTML/JS para acionar a janela de impressão do navegador (PDF / Impressora)
            st.markdown(
                """
                <button onclick="window.print()" style="
                    background-color: #2e7d32;
                    color: white;
                    padding: 12px 24px;
                    border: none;
                    border-radius: 6px;
                    cursor: pointer;
                    font-weight: bold;
                    font-size: 16px;
                    margin-top: 10px;">
                    🖨️ Imprimir Histórico / Salvar como PDF
                </button>
                """,
                unsafe_allow_html=True
            )
            
        with col_limpar:
            if st.button("🗑️ Limpar Todo o Histórico"):
                st.session_state.historico = []
                st.rerun()
