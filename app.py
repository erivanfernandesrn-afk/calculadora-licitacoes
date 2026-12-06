import pandas as pd
import streamlit as st

# 1. CONFIGURAÇÃO DA PÁGINA E TEMA ESCURO
st.set_page_config(
    page_title="Calculadora de Propostas — Licitações",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Estilização CSS direcionada sem quebrar componentes internos do Streamlit
st.markdown(
    """
    <style>
    .stApp, [data-testid="stSidebar"] {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
    .stApp p, .stApp label, [data-testid="stSidebar"] label, [data-testid="stSidebar"] p {
        color: #ffffff;
    }
    div[data-baseweb="input"] > div {
        background-color: #161b22;
        color: #ffffff;
    }
    input {
        color: #ffffff !important;
    }
    @media print {
        [data-testid="stSidebar"], header, footer, button {
            display: none !important;
        }
        .stApp {
            background-color: #ffffff !important;
            color: #000000 !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def fmt_brl(valor: float) -> str:
    """Formata um número float no padrão monetário brasileiro (R$ 1.234,56)."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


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
        "5. Histórico e Impressão",
    ],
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
            min_value=0.0,
            value=50801.87,
            step=100.0,
            format="%.2f",
        )
        aliquota_impostos = st.number_input(
            "Alíquota efetiva estimada de tributos (%)",
            min_value=0.0,
            value=8.00,
            step=0.5,
            format="%.2f",
        )
        margem_lucro = st.number_input(
            "Margem mínima de lucro desejada (%)",
            min_value=0.0,
            value=45.00,
            step=1.0,
            format="%.2f",
        )
        retencao = st.number_input(
            "Retenção / Percentual sobre líquido parcial (%)",
            min_value=0.0,
            max_value=100.0,
            value=7.00,
            step=0.5,
            format="%.2f",
        )

    # Cálculos da proposta
    execucao_com_impostos = custo_execucao * (1 + aliquota_impostos / 100)
    valor_proposta = execucao_com_impostos * (1 + margem_lucro / 100)
    liquido_parcial = valor_proposta - execucao_com_impostos
    valor_bruna = liquido_parcial * (retencao / 100)
    lucro_final = liquido_parcial - valor_bruna
    limite_minimo = execucao_com_impostos * (1 + margem_lucro / 100)

    with col_sugestao:
        st.subheader("Sugestão da Proposta")
        st.write(f"**Custo da execução:** {fmt_brl(custo_execucao)}")
        st.write(f"**Execução + impostos:** {fmt_brl(execucao_com_impostos)}")
        st.markdown(f"## Valor da Proposta: {fmt_brl(valor_proposta)}")

    st.markdown("---")
    st.subheader("Indicadores para Preencher a Proposta")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Custo (c/ impostos)", fmt_brl(execucao_com_impostos))
    m2.metric("Limite mínimo", fmt_brl(limite_minimo))
    m3.metric("Margem de lucro", fmt_brl(liquido_parcial))
    m4.metric("Lucro final", fmt_brl(lucro_final))

    st.markdown("<br>", unsafe_allow_html=True)

    df_resumo = pd.DataFrame(
        {
            "Indicador": ["LÍQUIDO PARCIAL", "VALOR BRUNA", "LUCRO"],
            "Valor (R$)": [
                fmt_brl(liquido_parcial),
                fmt_brl(valor_bruna),
                fmt_brl(lucro_final),
            ],
        }
    )
    st.table(df_resumo)

    if st.button("💾 Salvar Proposta no Histórico", type="primary"):
        st.session_state.historico.append(
            {
                "Custo Execução (R$)": fmt_brl(custo_execucao),
                "Impostos (%)": f"{aliquota_impostos:.2f}%",
                "Margem (%)": f"{margem_lucro:.2f}%",
                "Retenção (%)": f"{retencao:.2f}%",
                "Valor Proposta (R$)": fmt_brl(valor_proposta),
                "Lucro Final (R$)": fmt_brl(lucro_final),
            }
        )
        st.success(
            "Proposta salva no histórico com sucesso! Acesse o menu '5. Histórico e Impressão' para visualizar ou imprimir."
        )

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

# 6. MÓDULO 5: HISTÓRICO E IMPRESSÃO
elif modulo == "5. Histórico e Impressão":
    st.header("🖨️ Histórico de Propostas e Impressão")

    if not st.session_state.historico:
        st.info(
            "Nenhuma proposta foi salva até o momento. Calcule uma proposta no Módulo 1 e clique em 'Salvar Proposta no Histórico'."
        )
    else:
        df_hist = pd.DataFrame(st.session_state.historico)

        st.subheader("Propostas Salvas")
        st.dataframe(df_hist, width="stretch")

        st.markdown("---")
        col_imp, col_exp, col_limpar = st.columns([2, 2, 1])

        with col_imp:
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
                unsafe_allow_html=True,
            )

        with col_exp:
            csv_data = df_hist.to_csv(index=False).encode("utf-8-sig")
            st.download_button(
                label="📥 Baixar Histórico (CSV)",
                data=csv_data,
                file_name="historico_propostas_licitacao.csv",
                mime="text/csv",
            )

        with col_limpar:
            if st.button("🗑️ Limpar Todo o Histórico"):
                st.session_state.historico = []
                st.rerun()
