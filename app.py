import streamlit as st
import pandas as pd
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Calculadora de Propostas — Licitações",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Calculadora de Propostas para Licitações")
st.markdown("Sistema completo em uma única página: gestão de custos, logística, equipe, propostas, histórico e impressão.")

# Inicializar o histórico na sessão se não existir
if "historico_propostas" not in st.session_state:
    st.session_state.historico_propostas = []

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


# CSS para impressão limpa
st.markdown("""
    <style>
    @media print {
        [data-testid="stSidebar"], header, footer, .stButton, .stDownloadButton, .stTextInput, .stNumberInput {
            display: none !important;
        }
        .main .block-container {
            padding: 1rem !important;
            margin: 0 !important;
        }
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# SEÇÃO 1: CÁLCULO DO COMBUSTÍVEL
# ==========================================
with st.expander("⛽ 1. Cálculo do Combustível", expanded=False):
    col1, col2 = st.columns(2)
    with col1:
        st.session_state.km_total = st.number_input("Quilometragem total prevista (km)", value=float(st.session_state.km_total), step=100.0)
        st.session_state.consumo_medio = st.number_input("Consumo médio do veículo (km/litro)", value=float(st.session_state.consumo_medio), step=0.5)
    with col2:
        st.session_state.preco_gasolina = st.number_input("Preço da gasolina (R$/litro)", value=float(st.session_state.preco_gasolina), step=0.10)
        st.session_state.reserva_pct = st.number_input("Reserva de segurança (%)", value=float(st.session_state.reserva_pct), step=1.0)

    litros, sem_reserva, reserva, custo_comb_atual, custo_km = calc_combustivel()
    st.markdown("---")
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Litros necessários", f"{litros:,.2f} L".replace(".", ","))
    c2.metric("Custo sem reserva", formata_reais(sem_reserva))
    c3.metric("Valor da reserva", formata_reais(reserva))
    c4.metric("Custo total estimado", formata_reais(custo_comb_atual))
    c5.metric("Custo médio por km", formata_reais(custo_km))

if "custo_comb_atual" not in locals():
    _, _, _, custo_comb_atual, _ = calc_combustivel()

# ==========================================
# SEÇÃO 2: CARGA HORÁRIA E DIAS
# ==========================================
with st.expander("⏱️ 2. Carga Horária e Dias de Execução", expanded=False):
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

# ==========================================
# SEÇÃO 3: CUSTOS PREVISTOS
# ==========================================
with st.expander("📋 3. Custos Previstos", expanded=False):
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

    df_c, total_execucao_atual = calc_custos_previstos(custo_comb_atual)

    df_c_exibicao = df_c.copy()
    df_c_exibicao["Valor Unitário (R$)"] = df_c_exibicao["Valor Unitário (R$)"].apply(lambda x: formata_reais(x) if pd.notnull(x) else "-")
    df_c_exibicao["Valor Total (R$)"] = df_c_exibicao["Valor Total (R$)"].apply(formata_reais)

    st.markdown("---")
    st.table(df_c_exibicao)
    st.success(f"### TOTAL DE CUSTOS PREVISTOS: {formata_reais(total_execucao_atual)}")

if "total_execucao_atual" not in locals():
    _, total_execucao_atual = calc_custos_previstos(custo_comb_atual)

# ==========================================
# SEÇÃO 4: CALCULADORA GERAL DE PROPOSTAS
# ==========================================
st.markdown("---")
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
    st.write("**Custo da execução:**", formata_reais(custo_exec))
    st.write("**Execução + impostos:**", formata_reais(custos_mais_impostos))
    st.markdown(f"### **Valor da Proposta:** {formata_reais(proposta_sugerida)}")

st.markdown("---")
st.subheader("Indicadores para Preencher a Proposta")
i1, i2, i3, i4 = st.columns(4)
with i1:
    st.caption("Custo (c/ impostos)")
    st.subheader(formata_reais(custos_mais_impostos))
with i2:
    st.caption("Limite mínimo")
    st.subheader(formata_reais(limite_minimo))
with i3:
    st.caption("Margem de lucro")
    st.subheader(formata_reais(margem_lucro))
with i4:
    st.caption("Lucro final")
    st.subheader(formata_reais(lucro_final))

df_res = pd.DataFrame([
    {"Indicador": "LÍQUIDO PARCIAL", "Valor (R$)": formata_reais(liquido_parcial)},
    {"Indicador": "VALOR BRUNA", "Valor (R$)": formata_reais(valor_bruna)},
    {"Indicador": "LUCRO", "Valor (R$)": formata_reais(lucro_final)},
])
st.table(df_res)

# ==========================================
# SEÇÃO 5: SALVAR, HISTÓRICO E IMPRESSÃO
# ==========================================
st.markdown("---")
st.subheader("💾 Salvar Proposta Atual")
col_nome, col_btn, col_imp_atual = st.columns([3, 1, 1])
with col_nome:
    nome_proposta = st.text_input("Identificação da Proposta:", value="Proposta Licitação #1")
with col_btn:
    st.write(" ")
    st.write(" ")
    if st.button("💾 Salvar Proposta"):
        nova_proposta = {
            "titulo": nome_proposta,
            "custo_exec": custo_exec,
            "custos_mais_impostos": custos_mais_impostos,
            "proposta_sugerida": proposta_sugerida,
            "limite_minimo": limite_minimo,
            "liquido_parcial": liquido_parcial,
            "valor_bruna": valor_bruna,
            "lucro_final": lucro_final
        }
        st.session_state.historico_propostas.append(nova_proposta)
        st.success(f"Proposta '{nome_proposta}' salva com sucesso no Histórico!")
with col_imp_atual:
    st.write(" ")
    st.write(" ")
    if st.button("🖨️ Imprimir Página (PDF)"):
        components.html("<script>window.parent.print();</script>", height=0, width=0)

with st.expander("📂 Histórico de Propostas Salvas", expanded=False):
    if len(st.session_state.historico_propostas) == 0:
        st.info("Nenhuma proposta foi salva até o momento.")
    else:
        titulos = [p["titulo"] for p in st.session_state.historico_propostas]
        proposta_sel = st.selectbox("Selecione uma proposta salva:", titulos)
        p = next(item for item in st.session_state.historico_propostas if item["titulo"] == proposta_sel)

        st.markdown(f"### 📄 {p['titulo']}")
        hc1, hc2, hc3 = st.columns(3)
        hc1.metric("Custo da Execução", formata_reais(p["custo_exec"]))
        hc2.metric("Custo + Impostos", formata_reais(p["custos_mais_impostos"]))
        hc3.metric("Valor da Proposta Sugerida", formata_reais(p["proposta_sugerida"]))

        df_hist = pd.DataFrame([
            {"Indicador": "Custo (c/ impostos)", "Valor (R$)": formata_reais(p["custos_mais_impostos"])},
            {"Indicador": "Limite Mínimo", "Valor (R$)": formata_reais(p["limite_minimo"])},
            {"Indicador": "LÍQUIDO PARCIAL", "Valor (R$)": formata_reais(p["liquido_parcial"])},
            {"Indicador": "VALOR BRUNA (Retenção)", "Valor (R$)": formata_reais(p["valor_bruna"])},
            {"Indicador": "LUCRO FINAL", "Valor (R$)": formata_reais(p["lucro_final"])}
        ])
        st.table(df_hist)

        h_csv, h_del = st.columns(2)
        with h_csv:
            csv_data = df_hist.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Baixar em CSV/Excel",
                data=csv_data,
                file_name=f"{p['titulo'].lower().replace(' ', '_')}.csv",
                mime="text/csv"
            )
        with h_del:
            if st.button("🗑️ Excluir esta proposta"):
                st.session_state.historico_propostas = [item for item in st.session_state.historico_propostas if item["titulo"] != proposta_sel]
                st.rerun()
