# ==========================================================
# MAPA SATELITAL - DISTRIBUCIÓN DE GAS EN SANTA CRUZ
# ==========================================================

import folium
from datetime import datetime

# ---------------------- FECHA Y HORA ----------------------
fecha_actual = datetime.now()
fecha_formateada = fecha_actual.strftime("%d de %B de %Y | %H:%M:%S")

print("=" * 70)
print("      MAPA SATELITAL - SANTA CRUZ DE LA SIERRA")
print("      Distribución de Gas Natural — Con Tiempos")
print(f"      📅 Actualizado: {fecha_formateada}")
print("=" * 70)

# Coordenada central
santa_cruz_coords = [-17.7833, -63.1822]

# ✅ MAPA SATELITAL
mapa = folium.Map(
    location=santa_cruz_coords,
    zoom_start=13,
    max_zoom=18,
    tiles='https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}',
    attr='Imagen Satelital © Google',
    name='🌍 Vista Satelital'
)

# Capas adicionales
folium.TileLayer(
    tiles='https://mt1.google.com/vt/lyrs=y&x={x}&y={y}&z={z}',
    attr='Imagen Satelital © Google + Etiquetas',
    name='🌍 Satélite + Calles',
    overlay=False
).add_to(mapa)

folium.TileLayer(
    tiles='OpenStreetMap',
    name='🗺️ Mapa de Calles',
    overlay=False
).add_to(mapa)

# ---------------------- DATOS DE PLANTAS ----------------------
plantas = {
    'P1': {
        'nombre': 'Planicie Norte',
        'descripcion': 'Planta de almacenamiento y regulación',
        'direccion': 'Zona Norte, Santa Cruz',
        'coord': [-17.7500, -63.1700],
        'capacidad': '150,000 m³/mes',
        'tiempo_preparacion': '15 min',
        'color': '#d32f2f'
    },
    'P2': {
        'nombre': 'Planicie Sur',
        'descripcion': 'Planta principal de almacenamiento',
        'direccion': 'Zona Sur, Santa Cruz',
        'coord': [-17.8300, -63.1850],
        'capacidad': '200,000 m³/mes',
        'tiempo_preparacion': '10 min',
        'color': '#d32f2f'
    },
    'P3': {
        'nombre': 'Carretera a Cochabamba',
        'descripcion': 'Punto de ingreso desde gasoducto nacional',
        'direccion': 'Carretera a Cochabamba, Km 8',
        'coord': [-17.7900, -63.2500],
        'capacidad': '100,000 m³/mes',
        'tiempo_preparacion': '20 min',
        'color': '#d32f2f'
    }
}

# ---------------------- DATOS DE ZONAS ----------------------
zonas = {
    'Z1': {
        'nombre': 'Zona Norte',
        'descripcion': 'Equipetrol, Urbarí, San Julián',
        'coord': [-17.7600, -63.1750],
        'demanda': '120,000 m³/mes',
        'color': '#1976d2'
    },
    'Z2': {
        'nombre': 'Zona Centro',
        'descripcion': 'Centro comercial e histórico',
        'coord': [-17.7833, -63.1822],
        'demanda': '180,000 m³/mes',
        'color': '#1976d2'
    },
    'Z3': {
        'nombre': 'Zona Sur',
        'descripcion': 'Villa Dolores, 27 de Mayo, El Paraíso',
        'coord': [-17.8200, -63.1800],
        'demanda': '90,000 m³/mes',
        'color': '#1976d2'
    },
    'Z4': {
        'nombre': 'Zona Este',
        'descripcion': 'La Ramada, San Antonio, Los Álamos',
        'coord': [-17.7900, -63.1500],
        'demanda': '60,000 m³/mes',
        'color': '#1976d2'
    }
}

# ---------------------- RUTAS CON TIEMPOS ----------------------
# Formato: (planta_origen, zona_destino, volumen, tiempo_viaje)
rutas = [
    (0, 0, 90, '8 min'),  # P1 → Z1
    (0, 1, 60, '12 min'),  # P1 → Z2
    (1, 1, 120, '10 min'),  # P2 → Z2
    (1, 2, 80, '6 min'),  # P2 → Z3
    (2, 0, 30, '25 min'),  # P3 → Z1
    (2, 2, 10, '18 min'),  # P3 → Z3
    (2, 3, 60, '22 min')  # P3 → Z4
]

origenes = [plantas[k]['coord'] for k in ['P1', 'P2', 'P3']]
destinos = [zonas[k]['coord'] for k in ['Z1', 'Z2', 'Z3', 'Z4']]
nombres_plantas = list(plantas.keys())
nombres_zonas = list(zonas.keys())

# ---------------------- AGREGAR PLANTAS ----------------------
print("\n📍 Agregando Plantas...")
for clave, datos in plantas.items():
    popup_html = f'''
    <div style="min-width:300px; font-family:Arial; font-size:13px;">
        <h3 style="color:#d32f2f; margin:0 0 10px 0; border-bottom:2px solid #d32f2f; padding-bottom:6px;">
            🏭 {datos['nombre']}
        </h3>
        <p><strong>📝 Descripción:</strong><br>{datos['descripcion']}</p>
        <p><strong>📍 Ubicación:</strong><br>{datos['direccion']}</p>
        <p><strong>📦 Capacidad:</strong><br>{datos['capacidad']}</p>
        <p style="background:#fef3c7; padding:6px; border-radius:4px;">
            <strong>⏱️ Tiempo de despacho:</strong> {datos['tiempo_preparacion']}
        </p>
        <p><strong>🌐 Coordenadas:</strong><br>{datos['coord'][0]:.5f}, {datos['coord'][1]:.5f}</p>
        <p style="color:#666; font-size:11px; margin-top:10px; border-top:1px solid #eee; padding-top:5px;">
            📅 Actualizado: {fecha_formateada}
        </p>
    </div>
    '''
    folium.Marker(
        location=datos['coord'],
        popup=folium.Popup(popup_html, max_width=340),
        tooltip=f"🏭 {datos['nombre']}",
        icon=folium.Icon(color='red', icon='industry', prefix='fa')
    ).add_to(mapa)

# ---------------------- AGREGAR ZONAS ----------------------
print("📍 Agregando Zonas...")
for clave, datos in zonas.items():
    popup_html = f'''
    <div style="min-width:280px; font-family:Arial; font-size:13px;">
        <h3 style="color:#1976d2; margin:0 0 10px 0; border-bottom:2px solid #1976d2; padding-bottom:6px;">
            🏠 {datos['nombre']}
        </h3>
        <p><strong>📝 Sectores:</strong><br>{datos['descripcion']}</p>
        <p><strong>🔥 Demanda de gas:</strong><br>{datos['demanda']}</p>
        <p><strong>🌐 Coordenadas:</strong><br>{datos['coord'][0]:.5f}, {datos['coord'][1]:.5f}</p>
        <p style="color:#666; font-size:11px; margin-top:10px; border-top:1px solid #eee; padding-top:5px;">
            📅 Actualizado: {fecha_formateada}
        </p>
    </div>
    '''
    folium.Marker(
        location=datos['coord'],
        popup=folium.Popup(popup_html, max_width=320),
        tooltip=f"🏠 {datos['nombre']}",
        icon=folium.Icon(color='blue', icon='home', prefix='fa')
    ).add_to(mapa)

# ---------------------- DIBUJAR RUTAS CON TIEMPOS ----------------------
print("📍 Dibujando rutas con tiempos...")
for i, j, cantidad, tiempo in rutas:
    puntos = [origenes[i], destinos[j]]
    peso = 3 + (cantidad / 25)

    # Calcular tiempo total = preparación + viaje
    t_prep = plantas[nombres_plantas[i]]['tiempo_preparacion']
    total_html = f"<strong>⏱️ Tiempo total:</strong><br>Preparación: {t_prep}<br>Viaje: {tiempo}<br><strong>Total: ~{int(t_prep.split()[0]) + int(tiempo.split()[0])} min</strong>"

    folium.PolyLine(
        puntos,
        color='#00e676',
        weight=peso,
        opacity=0.85,
        popup=f"""
        <strong>🚚 Ruta: {plantas[nombres_plantas[i]]['nombre']} → {zonas[nombres_zonas[j]]['nombre']}</strong><br>
        <strong>📦 Volumen:</strong> {cantidad},000 m³/mes<br>
        <strong>🏭 Tiempo de despacho:</strong> {t_prep}<br>
        <strong>🛣️ Tiempo de entrega:</strong> {tiempo}<br>
        <strong>⏱️ Tiempo total:</strong> ~{int(t_prep.split()[0]) + int(tiempo.split()[0])} minutos
        """,
        tooltip=f"→ {tiempo} | {cantidad},000 m³"
    ).add_to(mapa)

# ---------------------- FECHA Y HORA EN EL MAPA ----------------------
fecha_html = f'''
<div style="position:fixed; top:15px; right:15px; z-index:9999; background:#ffffff; 
     padding:10px 15px; border-radius:6px; box-shadow:0 2px 8px rgba(0,0,0,0.2);
     font-family:Arial; font-size:12px; color:#333;">
    <strong>📅 Actualizado:</strong><br>
    {fecha_formateada}
</div>
'''
mapa.get_root().html.add_child(folium.Element(fecha_html))

# ---------------------- LEYENDA ----------------------
leyenda_html = '''
<div style="position:fixed; bottom:30px; right:15px; z-index:9999; background:#ffffff; 
     padding:15px 20px; border-radius:8px; box-shadow:0 2px 10px rgba(0,0,0,0.3);
     font-family:Arial; font-size:13px; line-height:1.8;">
    <h4 style="margin:0 0 10px 0; color:#333; border-bottom:1px solid #ddd; padding-bottom:5px;">
        📋 Leyenda
    </h4>
    <p style="margin:5px 0;">
        <span style="display:inline-block; width:18px; height:18px; background:#d32f2f; 
              border-radius:50%; margin-right:10px; text-align:center; line-height:18px; 
              color:white; font-size:11px;">🏭</span>
        Plantas de Almacenamiento
    </p>
    <p style="margin:5px 0;">
        <span style="display:inline-block; width:18px; height:18px; background:#1976d2; 
              border-radius:50%; margin-right:10px; text-align:center; line-height:18px; 
              color:white; font-size:11px;">🏠</span>
        Zonas de Consumo
    </p>
    <p style="margin:5px 0;">
        <span style="display:inline-block; width:22px; height:4px; background:#00e676; 
              margin-right:10px; vertical-align:middle; border-radius:2px;"></span>
        Rutas — Clic para ver tiempos
    </p>
    <p style="margin:8px 0 0 0; font-size:11px; color:#666; font-style:italic;">
        ⏱️ Despacho + Viaje = Tiempo Total
    </p>
</div>
'''
mapa.get_root().html.add_child(folium.Element(leyenda_html))

folium.LayerControl(collapsed=False).add_to(mapa)

# ---------------------- GUARDAR ----------------------
nombre_archivo = "mapa_satelital_santa_cruz.html"
mapa.save(nombre_archivo)

print(f"\n✅ ¡MAPA GENERADO CON ÉXITO!")
print(f"📄 Archivo: {nombre_archivo}")
print("\n⏱️ Resumen de tiempos:")
print("   • Planicie Norte:  Despacho en 15 min")
print("   • Planicie Sur:     Despacho en 10 min")
print("   • Carretera a Cochabamba: Despacho en 20 min")
print("\n💡 Clic sobre cada línea verde para ver:")
print("   → Tiempo de despacho + Tiempo de viaje = Tiempo total")
print("\n✅ FIN")
print("=" * 70)

