import json
import pandas as pd
from datetime import datetime

class IncidentService:
    def __init__(self, data_file='data/incidents.json'):
        self.data_file = data_file
    
    def get_incidents(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return pd.DataFrame(data['incidents'])
        except FileNotFoundError:
            return pd.DataFrame(columns=self.get_incident_fields().keys())
    
    def save_incident(self, incident_data):
        incidents = self.get_incidents().to_dict('records')
        incident_data['id'] = len(incidents) + 1
        incident_data['created_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        incident_data['status'] = 'active'
        
        incidents.append(incident_data)
        
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump({'incidents': incidents}, f, indent=2, ensure_ascii=False)
        
        return incident_data['id']
    
    def resolve_incident(self, incident_id):
        incidents = self.get_incidents().to_dict('records')
        for incident in incidents:
            if incident['id'] == incident_id:
                incident['status'] = 'resolved'
                incident['resolved_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                break
        
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump({'incidents': incidents}, f, indent=2, ensure_ascii=False)
    
    def get_incident_fields(self):
        return {
            'tipo': {
                'options': ['Avería Infraestructura', 'Avería Tren', 'Meteorología adversa', 
                           'Orden público/Fuerza mayor', 'Trabajos programados', 'Operaciones'],
                'required': True
            },
            'afectacion_territorio': {
                'options': ['Línea completa', 'Trayecto específico', 'Estación específica', 'Zona amplia'],
                'required': True
            },
            'linea': {
                'options': ['R1', 'R2', 'R2N', 'R2S', 'R3', 'R4', 'R7', 'R8', 'R11', 'R12', 'R13', 'R14', 'R15', 'R16', 'R17'],
                'required': True
            },
            'trayecto': {
                'type': 'text',
                'placeholder': 'Ej: Maçanet-Massanes - Arenys de Mar',
                'required': True
            },
            'repercusion': {
                'options': ['Afectación tren puntual', 'Demoras leves en la línea', 
                           'Demoras graves en la línea', 'Interrupción parcial del Servicio en la línea', 
                           'Interrupción total del Servicio en la línea'],
                'required': True
            },
            'acciones': {
                'options': ['Comunicación con los usuarios', 'Supresión parcial de servicios', 
                           'Trenes directos (Rodalies)', 'Trenes directos (Regionales)', 
                           'PAT Bus', 'PAT Otros transportes', 'PAT Renfe Servicios Comerciales'],
                'multiple': True
            },
            'acciones_resolucion': {
                'options': ['Técnicos de Adif trabajando', 'Por orden de Mossos/Bombers/Autoridad', 
                           'Previsión de solución en curso'],
                'multiple': True
            },
            'prevision_solucion': {
                'options': ['Fin del servicio en minutos', 'Fin del servicio en horas', 
                           'Duración indeterminada', 'Campo libre'],
                'required': True
            },
            'descripcion_breve': {
                'type': 'text_area',
                'placeholder': 'Descripción breve de la incidencia...',
                'required': True
            },
            'trenes_afectados': {
                'type': 'text_area',
                'placeholder': 'Lista de trenes afectados según Sitra+Gifo...'
            },
            'mensaje_xxss_cat': {'type': 'text_area', 'placeholder': 'Mensaje en CAT...'},
            'mensaje_xxss_cast': {'type': 'text_area', 'placeholder': 'Mensaje en CAST...'},
            'mensaje_xxss_eng': {'type': 'text_area', 'placeholder': 'Mensaje en ENG...'},
            'megafonia_estaciones_actual': {'type': 'text_area'},
            'megafonia_estaciones_propuesto': {'type': 'text_area'},
            'megafonia_trenes_actual': {'type': 'text_area'},
            'megafonia_trenes_propuesto': {'type': 'text_area'},
            'copernico_plantilla': {'type': 'text_area'},
            'sms_copernico_propuesto': {'type': 'text_area'},
            'clavero_incidencias': {'type': 'text'},
            'fecha_hora_afectacion': {'type': 'datetime'},
            'trenes_personal_principal': {'type': 'text_area'},
            'consecuencias': {'type': 'text_area'},
            'acciones_comerciales': {'type': 'text_area'},
            'gifo_trenes_anadidos': {'type': 'text_area'},
            'sitra_datos_circulacion': {'type': 'text_area'},
            'plataforma_embarcada_trenes_afectados': {'type': 'text_area'},
            'silenciar_anuncios_interior': {'type': 'checkbox'},
            'mensajes_genericos_puntos_criticos': {'type': 'text_area'},
            'mensajes_especificos_trenes_afectados': {'type': 'text_area'},
            'sia_barcelona_mensajes_predeterminados': {'type': 'text_area'},
            'silenciar_anuncios_no_prioritarios': {'type': 'checkbox'},
            'modificar_trenes_programados': {'type': 'checkbox'},
            'redes_sociales_mensaje_predeterminado': {'type': 'text_area'},
            'lanzar_plataformas_sociales': {'type': 'checkbox'}
        }
