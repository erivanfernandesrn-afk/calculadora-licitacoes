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
    "4. Carga Horária e Dias",
    "5. 📁 Pesquisas Guardadas"
])

# Função auxiliar para formatar em Reais (R$) no padrão brasileiro
def formata_reais(valor):
    if valor is None:
        return "-"
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# Inicialização de estados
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

if "historico_pesquisas" not in st.session_state:
    st.session_state.historico_pesquisas = []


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
        st.session_state.internet_unit = st.number_input("Internet/créditos — Valor unitário (R$)", value=float(st.session_state.internet_unit))
        st.session_state.internet_dias = st.number_input("Internet/créditos — Qtd", value=int(st.session_state.internet_dias))

    _, _, _, custo_comb_novo, _ = calc_combustivel()
    df_c, total_c = calc_custos_previstos(custo_comb_novo)
    
    df_c_exibicao = df_c.copy()
    df_c_exibicao["Valor Unitário (R$)"] = df_c_exibicao["Valor Unitário (R$)"].apply(lambda x: formata_reais(x) if pd.notnull(x) else "-")
    df_c_exibicao["Valor Total (R$)"] = df_c_exibicao["Valor Total (R$)"].apply(formata_reais)

    st.markdown("---")
    st.table(df_c_exibicao)
    st.success(f"### TOTAL DE CUSTOS PREVISTOS: {formata_reais(total_c)}")

elif pagina == "5. 📁 Pesquisas Guardadas":
    st.header("📁 Pesquisas & Propostas Guardadas")
    if not st.session_state.historico_pesquisas:
        st.info("Nenhuma pesquisa guardada ainda. Faça uma simulação no módulo 1 e clique em 'Guardar Pesquisa'.")
    else:
        df_hist = pd.DataFrame(st.session_state.historico_pesquisas)
        st.dataframe(df_hist, use_container_width=True)
        
        csv = df_hist.to_csv(index=False).encode('utf-8-sig')
        st.download_button(
            label="📥 Descarregar Histórico em Excel (CSV)",
            data=csv,
            file_name="historico_pesquisas_licitacao.csv",
            mime="text/csv",
        )
        if st.button("🗑️ Limpar Histórico"):
            st.session_state.historico_pesquisas = []
            st.rerun()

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

    st.markdown("---")
    st.subheader("💾 Guardar esta Pesquisa")
    c_nome, c_bot = st.columns([3, 1])
    with c_nome:
        nome_pesquisa = st.text_input("Nome / Identificador da Licitação ou Pesquisa:", value=f"Pesquisa {len(st.session_state.historico_pesquisas) + 1}")
    with c_bot:
        st.write("")
        st.write("")
        if st.button("Guardar no Histórico"):
            st.session_state.historico_pesquisas.append({
                "Identificador": nome_pesquisa,
                "Entrevistas Totais": st.session_state.entrevistas_totais,
                "Custo Execução": formata_reais(custo_exec),
                "Custo c/ Impostos": formata_reais(custos_mais_impostos),
                "Valor Proposta": formata_reais(proposta_sugerida),
                "Limite Mínimo": formata_reais(limite_minimo),
                "Lucro Final": formata_reais(lucro_final)
            })
            st.success(f"Pesquisa '{nome_pesquisa}' guardada no módulo 5!")
