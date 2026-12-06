Conversa com o Gemini
Tenho esses dados em um programa: import streamlit as st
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

elif pagina == "5. Histórico e Impressão":
    st.header("💾 Histórico de Propostas Salvas")
    
    if len(st.session_state.historico_propostas) == 0:
        st.info("Nenhuma proposta foi salva até o momento. Calcule uma proposta no módulo '1. Calculadora Geral de Propostas' e clique em 'Salvar Proposta'.")
    else:
        titulos = [p["titulo"] for p in st.session_state.historico_propostas]
        proposta_sel = st.selectbox("Selecione a proposta salva para visualizar ou imprimir:", titulos)
        
        p = next(item for item in st.session_state.historico_propostas if item["titulo"] == proposta_sel)
        
        # CSS para impressão sem ocultar o conteúdo principal
        st.markdown("""
            <style>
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
        
        st.markdown(f"## 📄 Relatório da Proposta: {p['titulo']}")
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Custo da Execução", formata_reais(p["custo_exec"]))
        c2.metric("Custo + Impostos", formata_reais(p["custos_mais_impostos"]))
        c3.metric("Valor da Proposta Sugerida", formata_reais(p["proposta_sugerida"]))
        
        st.markdown("---")
        st.subheader("Detalhamento Financeiro")
        
        df_hist = pd.DataFrame([
            {"Indicador": "Custo (c/ impostos)", "Valor (R$)": formata_reais(p["custos_mais_impostos"])},
            {"Indicador": "Limite Mínimo", "Valor (R$)": formata_reais(p["limite_minimo"])},
            {"Indicador": "LÍQUIDO PARCIAL", "Valor (R$)": formata_reais(p["liquido_parcial"])},
            {"Indicador": "VALOR BRUNA (Retenção)", "Valor (R$)": formata_reais(p["valor_bruna"])},
            {"Indicador": "LUCRO FINAL", "Valor (R$)": formata_reais(p["lucro_final"])}
        ])
        st.table(df_hist)
        
        st.markdown("---")
        col_imp, col_csv, col_del = st.columns(3)
        
        with col_imp:
            if st.button("🖨️ Imprimir Proposta (PDF)"):
                components.html("""
                    <script>
                        window.parent.print();
                    </script>
                """, height=0, width=0)
        
        with col_csv:
            csv_data = df_hist.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Baixar em CSV/Excel",
                data=csv_data,
                file_name=f"{p['titulo'].lower().replace(' ', '_')}.csv",
                mime="text/csv"
            )
            
        with col_del:
            if st.button("🗑️ Excluir esta proposta"):
                st.session_state.historico_propostas = [item for item in st.session_state.historico_propostas if item["titulo"] != proposta_sel]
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
    st.subheader("💾 Salvar esta Proposta no Histórico")
    col_nome, col_btn = st.columns([3, 1])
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
Python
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
