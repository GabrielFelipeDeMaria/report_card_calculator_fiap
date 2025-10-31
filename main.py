import streamlit as st
import numpy as np

def calcular_nota_provinhas(checkpoints, sprints):

    checkpoints.sort(reverse=True)
    melhores_cps = checkpoints[:2]

    notas_provinhas_validas = melhores_cps + sprints

    if notas_provinhas_validas:
        nota_provinhas = np.mean(notas_provinhas_validas)
    else:
        nota_provinhas = 0
        
    return nota_provinhas, melhores_cps

def calcular_nota_semestre(nota_provinhas, nota_gs):
    nota_semestre = (nota_provinhas * 0.4) + (nota_gs * 0.6)
    return nota_semestre

# --- FRONT-END E INTERFACE (STREAMLIT) ---

st.title("Calculadora de Média da FIAP")
st.markdown("Insira as notas de cada semestre para calcular sua média anual e status de aprovação.")

# 1. Entrada do Nome da Matéria
materia = st.text_input("Qual matéria é esta?", "")

# --- Estrutura de Abas para Organizar Semestre 1 e 2 ---
tab1, tab2, tab_resultado = st.tabs(["1º Semestre (40%)", "2º Semestre (60%)", "Resultado Final"])

# --- COLETA DE DADOS DO 1º SEMESTRE ---
with tab1:
    st.header("Notas do 1º Semestre")
    
    # 3 Checkpoints
    st.subheader("Checkpoints (3 notas - 2 melhores contam)")
    cp1_s1 = st.number_input("CP 1", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='cp1s1')
    cp2_s1 = st.number_input("CP 2", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='cp2s1')
    cp3_s1 = st.number_input("CP 3", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='cp3s1')
    checkpoints_s1 = [cp1_s1, cp2_s1, cp3_s1]
    
    # 2 Sprints
    st.subheader("Sprints (2 notas)")
    sp1_s1 = st.number_input("Sprint 1", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='sp1s1')
    sp2_s1 = st.number_input("Sprint 2", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='sp2s1')
    sprints_s1 = [sp1_s1, sp2_s1]
    
    # Global Solution
    st.subheader("Global Solution (GS - 60% do Semestre)")
    gs_s1 = st.number_input("Nota da GS", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='gs_s1')

# --- COLETA DE DADOS DO 2º SEMESTRE ---
with tab2:
    st.header("Notas do 2º Semestre")
    
    # 3 Checkpoints
    st.subheader("Checkpoints (3 notas - 2 melhores contam)")
    cp1_s2 = st.number_input("CP 1", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='cp1s2')
    cp2_s2 = st.number_input("CP 2", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='cp2s2')
    cp3_s2 = st.number_input("CP 3", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='cp3s2')
    checkpoints_s2 = [cp1_s2, cp2_s2, cp3_s2]
    
    # 2 Sprints
    st.subheader("Sprints (2 notas)")
    sp1_s2 = st.number_input("Sprint 1", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='sp1s2')
    sp2_s2 = st.number_input("Sprint 2", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='sp2s2')
    sprints_s2 = [sp1_s2, sp2_s2]
    
    # Global Solution
    st.subheader("Global Solution (GS - 60% do Semestre)")
    gs_s2 = st.number_input("Nota da GS", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key='gs_s2')

# --- CÁLCULOS E RESULTADO FINAL ---

# Cálculo do Semestre 1
nota_provinhas_s1, melhores_cps_s1 = calcular_nota_provinhas(checkpoints_s1, sprints_s1)
nota_s1 = calcular_nota_semestre(nota_provinhas_s1, gs_s1)

# Cálculo do Semestre 2
nota_provinhas_s2, melhores_cps_s2 = calcular_nota_provinhas(checkpoints_s2, sprints_s2)
nota_s2 = calcular_nota_semestre(nota_provinhas_s2, gs_s2)

# Cálculo da Nota Anual Final
nota_final_anual = (nota_s1 * 0.4) + (nota_s2 * 0.6)
media_minima = 60
status = "APROVADO" if nota_final_anual >= media_minima else "REPROVADO"

# --- EXIBIÇÃO DO RESULTADO ---
with tab_resultado:
    st.header(f"Resultado Final da Matéria: {materia.upper()}")
    
    # Exibe o Status
    if status == "APROVADO":
        st.success(f"🎉 STATUS: {status}")
    else:
        st.error(f"⚠️ STATUS: {status}")
        
    st.metric(label="NOTA ANUAL TOTAL", value=f"{nota_final_anual:.2f}", help=f"Média mínima para aprovação: {media_minima}")

    st.subheader("Detalhes dos Semestres")
    
    # Tabela com os resultados
    dados_tabela = {
        "Semestre": ["1º Semestre (40%)", "2º Semestre (60%)"],
        "Média CP/Sprint (40%)": [f"{nota_provinhas_s1:.2f}", f"{nota_provinhas_s2:.2f}"],
        "Nota GS (60%)": [f"{gs_s1:.2f}", f"{gs_s2:.2f}"],
        "NOTA FINAL DO SEMESTRE": [f"{nota_s1:.2f}", f"{nota_s2:.2f}"]
    }
    st.table(dados_tabela)

    st.caption(f"A sua nota anual é calculada por: ({nota_s1:.2f} * 0.4) + ({nota_s2:.2f} * 0.6) = **{nota_final_anual:.2f}**")