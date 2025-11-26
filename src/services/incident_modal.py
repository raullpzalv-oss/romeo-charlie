import streamlit as st
from datetime import datetime

def show_incident_modal(incident):
    """Pop-up de visualización de incidencia existente"""
    
    st.markdown("""
    <style>
    .modal-overlay {
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background-color: rgba(0,0,0,0.8);
        z-index: 999;
    }
    .modal-content {
        position: fixed;
        top: 50%; left: 50%;
        transform: translate(-50%, -50%);
        background: #0E1117;
        padding: 2rem;
        border-radius: 10px;
        z-index: 1000;
        width: 90%;
        max-width: 1000px;
        max-height: 85vh;
        overflow-y: auto;
        border: 2px solid #FF4B4B;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="modal-overlay"></div>', unsafe_allow_html=True)
    
    with st.container():
        st.markdown('<div class="modal-content">', unsafe_allow_html=True)
        
        # Header
        col1, col2 = st.columns([4, 1])
        with col1:
            st.subheader(f"📋 Incidencia #{incident['id']} - Línea {incident.get('linea', 'N/A')}")
        with col2:
            if st.button("✕ Cerrar", key="close_detail"):
                st.session_state.show_incident_detail = False
                st.session_state.selected_incident = None
                st.rerun()
        
        st.markdown("---")
        
        # Pestañas para organizar la información
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Información Principal", "📢 Comunicación", "🔧 Sistemas", "🚊 Operaciones"])
        
        with tab1:
            show_basic_info_tab(incident)
        
        with tab2:
            show_communication_tab(incident)
        
        with tab3:
            show_systems_tab(incident)
        
        with tab4:
            show_operations_tab(incident)
        
        # Botones de acción
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        with col2:
            if st.button("✅ Resolver Incidencia", type="primary", use_container_width=True):
                st.success(f"Incidencia #{incident['id']} marcada como resuelta")
                # Aquí iría la lógica para resolver

def show_create_modal(incident_service):
    """Pop-up para crear nueva incidencia"""
    
    st.markdown("""
    <style>
    .modal-overlay {
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background-color: rgba(0,0,0,0.8);
        z-index: 999;
    }
    .modal-content {
        position: fixed;
        top: 50%; left: 50%;
        transform: translate(-50%, -50%);
        background: #0E1117;
        padding: 2rem;
        border-radius: 10px;
        z-index: 1000;
        width: 95%;
        max-width: 1200px;
        max-height: 90vh;
        overflow-y: auto;
        border: 2px solid #00FF00;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="modal-overlay"></div>', unsafe_allow_html=True)
    
    with st.container():
        st.markdown('<div class="modal-content">', unsafe_allow_html=True)
        
        col1, col2 = st.columns([4, 1])
        with col1:
            st.subheader("➕ Crear Nueva Incidencia")
        with col2:
            if st.button("✕ Cancelar", key="close_create"):
                st.session_state.show_create_incident = False
                st.rerun()
        
        st.markdown("---")
        
        # Formulario de creación
        with st.form("nueva_incidencia_form"):
            incident_data = {}
            fields_config = incident_service.get_incident_fields()
            
            # Pestañas para el formulario de creación
            create_tab1, create_tab2, create_tab3, create_tab4 = st.tabs([
                "🚨 Datos Básicos", "📢 Comunicación", "🔧 Integraciones", "🚊 Operaciones"
            ])
            
            with create_tab1:
                col1, col2 = st.columns(2)
                
                with col1:
                    incident_data['tipo'] = st.selectbox(
                        "Tipo de incidencia *",
                        options=fields_config['tipo']['options'],
                        help="Selecciona el tipo de incidencia"
                    )
                    
                    incident_data['afectacion_territorio'] = st.selectbox(
                        "Afectación territorio *",
                        options=fields_config['afectacion_territorio']['options']
                    )
                    
                    incident_data['linea'] = st.selectbox(
                        "Línea *",
                        options=fields_config['linea']['options']
                    )
                    
                    incident_data['trayecto'] = st.text_input(
                        "Trayecto afectado *",
                        placeholder="Ej: Maçanet-Massanes - Arenys de Mar"
                    )
                
                with col2:
                    incident_data['repercusion'] = st.selectbox(
                        "Repercusión *",
                        options=fields_config['repercusion']['options']
                    )
                    
                    incident_data['acciones'] = st.multiselect(
                        "Acciones a implementar",
                        options=fields_config['acciones']['options'],
                        help="Selecciona una o varias acciones"
                    )
                    
                    incident_data['acciones_resolucion'] = st.multiselect(
                        "Acciones para la resolución",
                        options=fields_config['acciones_resolucion']['options']
                    )
                    
                    incident_data['prevision_solucion'] = st.selectbox(
                        "Previsión de solución *",
                        options=fields_config['prevision_solucion']['options']
                    )
                
                incident_data['descripcion_breve'] = st.text_area(
                    "Descripción breve *",
                    placeholder="Describe brevemente la incidencia...",
                    height=100
                )
                
                incident_data['trenes_afectados'] = st.text_area(
                    "Trenes afectados",
                    placeholder="Indica los trenes afectados según Sitra+Gifo...",
                    height=80
                )
            
            with create_tab2:
                st.subheader("Mensajes XXSS")
                incident_data['mensaje_xxss_cat'] = st.text_area("Catalán", height=60)
                incident_data['mensaje_xxss_cast'] = st.text_area("Castellano", height=60)
                incident_data['mensaje_xxss_eng'] = st.text_area("Inglés", height=60)
                
                st.subheader("Megafonía Estaciones")
                incident_data['megafonia_estaciones_actual'] = st.text_area("Mensaje actual", height=60)
                incident_data['megafonia_estaciones_propuesto'] = st.text_area("Mensaje propuesto", height=60)
                
                st.subheader("Megafonía Trenes")
                incident_data['megafonia_trenes_actual'] = st.text_area("Mensaje actual trenes", height=60)
                incident_data['megafonia_trenes_propuesto'] = st.text_area("Mensaje propuesto trenes", height=60)
            
            with create_tab3:
                st.subheader("Copernico")
                incident_data['copernico_plantilla'] = st.text_area("Datos según plantilla", height=80)
                incident_data['sms_copernico_propuesto'] = st.text_area("SMS Copernico propuesto", height=60)
                
                col1, col2 = st.columns(2)
                with col1:
                    incident_data['clavero_incidencias'] = st.text_input("Clavero incidencias")
                    incident_data['fecha_hora_afectacion'] = st.datetime_input("Fecha y hora afectación")
                
                with col2:
                    incident_data['silenciar_anuncios_interior'] = st.checkbox("Silenciar anuncios interior trenes")
                    incident_data['silenciar_anuncios_no_prioritarios'] = st.checkbox("Silenciar anuncios no prioritarios SIA")
                    incident_data['modificar_trenes_programados'] = st.checkbox("Modificar trenes programados")
                    incident_data['lanzar_plataformas_sociales'] = st.checkbox("Lanzar a plataformas sociales")
            
            with create_tab4:
                incident_data['trenes_personal_principal'] = st.text_area("Trenes y personal principal", height=80)
                incident_data['consecuencias'] = st.text_area("Consecuencias", height=80)
                incident_data['acciones_comerciales'] = st.text_area("Acciones comerciales", height=80)
                incident_data['gifo_trenes_anadidos'] = st.text_area("GIFO - Trenes añadidos", height=80)
                incident_data['sitra_datos_circulacion'] = st.text_area("SITRA - Datos circulación", height=80)
                incident_data['plataforma_embarcada_trenes_afectados'] = st.text_area("Plataforma embarcada - Trenes afectados", height=80)
                incident_data['mensajes_genericos_puntos_criticos'] = st.text_area("Mensajes genéricos puntos críticos", height=80)
                incident_data['mensajes_especificos_trenes_afectados'] = st.text_area("Mensajes específicos trenes afectados", height=80)
                incident_data['sia_barcelona_mensajes_predeterminados'] = st.text_area("SIA Barcelona - Mensajes predeterminados", height=80)
                incident_data['redes_sociales_mensaje_predeterminado'] = st.text_area("Redes sociales - Mensaje predeterminado", height=80)
            
            # Botón de envío
            st.markdown("---")
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if st.form_submit_button("🚀 Crear Incidencia", type="primary", use_container_width=True):
                    # Validar campos requeridos
                    required_fields = ['tipo', 'linea', 'trayecto', 'repercusion', 'prevision_solucion', 'descripcion_breve']
                    missing_fields = [field for field in required_fields if not incident_data.get(field)]
                    
                    if missing_fields:
                        st.error(f"❌ Faltan campos obligatorios: {', '.join(missing_fields)}")
                    else:
                        new_id = incident_service.save_incident(incident_data)
                        st.success(f"✅ Incidencia #{new_id} creada correctamente!")
                        st.session_state.show_create_incident = False
                        st.rerun()

def show_basic_info_tab(incident):
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**📊 Información Básica**")
        st.write(f"**Tipo:** {incident.get('tipo', 'N/A')}")
        st.write(f"**Línea:** {incident.get('linea', 'N/A')}")
        st.write(f"**Trayecto:** {incident.get('trayecto', 'N/A')}")
        st.write(f"**Afectación territorio:** {incident.get('afectacion_territorio', 'N/A')}")
        
        st.markdown("**🔄 Estado**")
        st.write(f"**Repercusión:** {incident.get('repercusion', 'N/A')}")
        st.write(f"**Previsión solución:** {incident.get('prevision_solucion', 'N/A')}")
        st.write(f"**Creada:** {incident.get('created_at', 'N/A')}")
    
    with col2:
        st.markdown("**🔧 Acciones**")
        acciones = incident.get('acciones', [])
        if isinstance(acciones, list):
            for accion in acciones:
                st.write(f"• {accion}")
        else:
            st.write(acciones)
        
        st.markdown("**🛠️ Resolución**")
        acciones_res = incident.get('acciones_resolucion', [])
        if isinstance(acciones_res, list):
            for accion in acciones_res:
                st.write(f"• {accion}")
        else:
            st.write(acciones_res)
    
    st.markdown("**📝 Descripción**")
    st.info(incident.get('descripcion_breve', 'No hay descripción disponible'))
    
    st.markdown("**🚊 Trenes Afectados**")
    st.text(incident.get('trenes_afectados', 'No especificado'))

def show_communication_tab(incident):
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🗣️ Mensajes XXSS**")
        st.text_area("CAT", incident.get('mensaje_xxss_cat', ''), height=80, key="xxss_cat_view")
        st.text_area("CAST", incident.get('mensaje_xxss_cast', ''), height=80, key="xxss_cast_view")
        st.text_area("ENG", incident.get('mensaje_xxss_eng', ''), height=80, key="xxss_eng_view")
    
    with col2:
        st.markdown("**📢 Megafonía Estaciones**")
        st.text_area("Actual", incident.get('megafonia_estaciones_actual', ''), height=60, key="meg_est_act_view")
        st.text_area("Propuesto", incident.get('megafonia_estaciones_propuesto', ''), height=60, key="meg_est_prop_view")
        
        st.markdown("**🚆 Megafonía Trenes**")
        st.text_area("Actual", incident.get('megafonia_trenes_actual', ''), height=60, key="meg_ren_act_view")
        st.text_area("Propuesto", incident.get('megafonia_trenes_propuesto', ''), height=60, key="meg_ren_prop_view")

def show_systems_tab(incident):
    st.markdown("**🔗 Integraciones**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**📟 Copernico**")
        st.text_area("Plantilla", incident.get('copernico_plantilla', ''), height=100, key="cop_plant_view")
        st.text_area("SMS Propuesto", incident.get('sms_copernico_propuesto', ''), height=80, key="cop_sms_view")
        
        st.write(f"**Clavero:** {incident.get('clavero_incidencias', 'N/A')}")
    
    with col2:
        st.markdown("**⚙️ Configuraciones**")
        configs = [
            ('Silenciar anuncios interior', 'silenciar_anuncios_interior'),
            ('Silenciar anuncios SIA', 'silenciar_anuncios_no_prioritarios'),
            ('Modificar trenes programados', 'modificar_trenes_programados'),
            ('Lanzar redes sociales', 'lanzar_plataformas_sociales')
        ]
        
        for label, key in configs:
            value = incident.get(key, False)
            status = "✅ Activado" if value else "❌ No activado"
            st.write(f"{status} - {label}")

def show_operations_tab(incident):
    st.markdown("**🚊 Datos Operativos**")
    
    operational_fields = [
        ('Trenes y personal', 'trenes_personal_principal'),
        ('Consecuencias', 'consecuencias'),
        ('Acciones comerciales', 'acciones_comerciales'),
        ('GIFO - Trenes añadidos', 'gifo_trenes_anadidos'),
        ('SITRA - Datos circulación', 'sitra_datos_circulacion'),
        ('Plataforma embarcada', 'plataforma_embarcada_trenes_afectados'),
        ('Mensajes puntos críticos', 'mensajes_genericos_puntos_criticos'),
        ('Mensajes trenes específicos', 'mensajes_especificos_trenes_afectados'),
        ('SIA Barcelona', 'sia_barcelona_mensajes_predeterminados'),
        ('Redes sociales', 'redes_sociales_mensaje_predeterminado')
    ]
    
    for label, key in operational_fields:
        value = incident.get(key, '')
        if value:
            st.markdown(f"**{label}**")
            st.text_area("", value, height=60, key=f"ops_{key}", label_visibility="collapsed")
