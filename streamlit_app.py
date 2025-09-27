import streamlit as st

# Configuração da página
st.set_page_config(page_title="PETE - Transporte Escolar", layout="wide")

# ----------------------------
# Cabeçalho
# ----------------------------
with st.container():
    st.title("Análise do Repasse de Recursos - PETE")
    st.subheader("Autora: Sabrina Ribeiro de Souza")
    st.write("""
    O Programa Estadual do Transporte Escolar (PETE) tem como objetivo garantir que os alunos 
    da rede pública de ensino residentes no meio rural tenham acesso ao transporte escolar de forma segura e contínua. 

    Este aplicativo tem como tema a **Análise do Repasse de Recursos do PETE entre os municípios do Espírito Santo**.
    """)

# ----------------------------
# Menu lateral
# ----------------------------
with st.sidebar:
    st.header("Menu de Navegação")
    page = st.radio(
        "Selecione a seção:",
        ["Introdução", "Dashboard", "Análises Detalhadas", "Conclusões", "Bases de Dados"]
    )

# ----------------------------
# Conteúdo principal por seção
# ----------------------------

if page == "Introdução":
    with st.container():
        st.header("📌 Introdução")
        st.write("Nesta versão inicial, apresentamos apenas a estrutura do app (sem dados).")

elif page == "Dashboard":
    with st.container():
        st.header("📊 Dashboard (Placeholder)")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Repasse Total", "R$ --")
        with col2:
            st.metric("Média por Município", "R$ --")
        with col3:
            st.metric("Ano mais Recente", "--")
        st.write("Gráficos e tabelas serão adicionados futuramente.")

elif page == "Análises Detalhadas":
    with st.container():
        st.header("🔎 Análises Detalhadas (Placeholder)")
        col1, col2 = st.columns([2, 1])
        with col1:
            st.write("Espaço reservado para gráficos comparativos.")
        with col2:
            st.write("Espaço reservado para observações e análises.")

elif page == "Conclusões":
    with st.container():
        st.header("✅ Conclusões")
        st.write("Espaço reservado para o resumo dos resultados e insights futuros.")

elif page == "Bases de Dados":
    with st.container():
        st.header("📂 Bases de Dados previstas")
        st.markdown("""
        - **SEDU/ES** → Informações sobre o Programa Estadual do Transporte Escolar (PETE).  
        - **IBGE** → Dados populacionais e geográficos dos municípios.  
        - **MEC** → Informações complementares sobre transporte escolar.  
        """)

# ----------------------------
# Rodapé
# ----------------------------
with st.container():
    st.markdown("---")
    st.write("© 2025 - Desenvolvido por **Sabrina Ribeiro de Souza** | Versão Inicial (sem dados)")