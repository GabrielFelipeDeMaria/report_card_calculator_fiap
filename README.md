# 📊 Calculadora de Boletim - FIAP

Essa é uma **calculadora de média de notas** desenvolvida em **Python com Streamlit**, criada para ajudar estudantes da **FIAP** a calcular a média anual das disciplinas com base nas notas de checkpoints, sprints e Global Solution (GS) de cada semestre.

📌 *Projeto acadêmico simples e funcional para consulta de médias semestrais e status de aprovação final.*

---

## 🚀 Visão Geral

A aplicação permite que você:

✔️ Insira notas dos **checkpoints (3)** e **sprints (2)**  
✔️ Calcule automaticamente a média semestral usando as **2 melhores notas de checkpoints + sprints**  
✔️ Insira a nota de **Global Solution (GS)** (60% da nota do semestre)  
✔️ Veja a média anual final e o status de aprovação (*APROVADO* ou *REPROVADO*)

🧠 A nota anual é calculada da seguinte forma:

- **Semestre 1**: 40% da nota total
- **Semestre 2**: 60% da nota total  
- Média mínima para aprovação: **60 pontos**

---

## 🛠️ Como Funciona

O cálculo acontece em três etapas:

1. **Seleciona as melhores notas de checkpoints + sprints para cada semestre**
2. **Calcula a média ponderada entre provinhas (40%) e GS (60%)**
3. **Calcula a média final anual e mostra o resultado com um status visual**

---

## 📋 Pré-requisitos

Antes de executar, certifique-se de ter:

- Python 3.7+
- Streamlit
- NumPy

---

## 📥 Como executar

### 1. Clone o repositório

git clone https://github.com/GabrielFelipeDeMaria/report_card_calculator_fiap.git
cd report_card_calculator_fiap

### 2. Instale as dependências

pip install streamlit numpy

### 3. Execute a aplicação

streamlit run main.py

