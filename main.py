import streamlit as st
import pandas as pd
from datetime import datetime

# Configuración estética
st.set_page_config(page_title="Wolfxell CRM Pro", page_icon="⚡", layout="wide")

# --- ESTILOS PERSONALIZADOS ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #007bff; color: white; }
    </style>
    """, unsafe_allow_index=True)

# --- LOGIN SIMPLIFICADO ---
if 'autenticado' not in st.session_state:
    st.session_state['autenticado'] = False

if not st.session_state['autenticado']:
    st.title("🔐 Acceso Wolfxell CRM")
    usuario = st.text_input("Usuario")
    clave = st.text_input("Contraseña", type="password")
    if st.button("Entrar"):
        if usuario == "admin" and clave == "wolfxell2026": # Cambia esto luego
            st.session_state['autenticado'] = True
            st.rerun()
        else:
            st.error("Usuario o clave incorrectos")
    st.stop()

# --- CUERPO DEL CRM ---
st.sidebar.title(f"Bienvenido, {usuario}")
menu = st.sidebar.radio("Ir a:", ["Registrar Venta", "Mis Contratos", "Dashboard Admin"])

if menu == "Registrar Venta":
    st.header("📝 Carga de Nuevo Contrato")
    
    with st.form("venta_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            cliente = st.text_input("Nombre Completo del Cliente")
            dni = st.text_input("DNI / NIE / CIF")
            cups = st.text_input("CUPS (20 o 22 caracteres)")
            telefono = st.text_input("Teléfono de contacto")
            
        with col2:
            compania = st.selectbox("Compañía Destino", ["Endesa", "Iberdrola", "Naturgy", "TotalEnergies", "Repson", "Otra"])
            potencia = st.number_input("Potencia Contratada (kW)", min_value=0.0, step=0.1)
            tipo_contrato = st.selectbox("Tipo", ["Luz", "Gas", "Dual"])
            archivo = st.file_uploader("Subir foto del contrato o DNI", type=['pdf', 'jpg', 'png'])

        notas = st.text_area("Observaciones adicionales")
        
        btn_guardar = st.form_submit_button("Subir Contrato a Sistema")

    if btn_guardar:
        # Aquí la lógica enviará los datos a Supabase (te daré ese paso luego)
        st.success(f"✅ Contrato de {cliente} enviado correctamente. Pendiente de validación.")

elif menu == "Mis Contratos":
    st.header("📋 Tus Ventas del Mes")
    # Aquí filtraremos para que el comercial SOLO vea sus filas
    data_fake = pd.DataFrame({
        "Fecha": ["2026-04-10", "2026-04-12"],
        "Cliente": ["Juan Pérez", "Maria Garcia"],
        "CUPS": ["ES00...", "ES01..."],
        "Estado": ["Pendiente", "Firmado"]
    })
    st.table(data_fake)

elif menu == "Dashboard Admin":
    if usuario == "admin":
        st.header("📊 Resumen General de Wolfxell")
        st.metric("Ventas Totales Hoy", "12", "+2")
        # Aquí verías la lista completa de TODO el equipo
    else:
        st.error("No tienes permisos para ver esta sección.")
