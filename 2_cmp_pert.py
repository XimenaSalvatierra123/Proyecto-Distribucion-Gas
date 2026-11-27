# ==========================================================
# PARTE 2: CPM/PERT - PLANIFICACIÓN DE PROYECTO
# ==========================================================

from datos import actividades, orden_actividades

print("="*60)
print("      CPM/PERT - RUTA CRÍTICA DEL PROYECTO")
print("="*60)

# Calcular tiempos tempranos (ES y EF)
for clave in orden_actividades:
    act = actividades[clave]
    if act['prec']:
        act['ES'] = max(actividades[p]['EF'] for p in act['prec'])
    else:
        act['ES'] = 0
    act['EF'] = act['ES'] + act['dur']

duracion_total = actividades['F']['EF']

# Calcular tiempos tardíos (LS y LF)
orden_inverso = list(reversed(orden_actividades))
for clave in orden_inverso:
    act = actividades[clave]
    sucesores = [k for k, v in actividades.items() if clave in v['prec']]
    if sucesores:
        act['LF'] = min(actividades[s]['LS'] for s in sucesores)
    else:
        act['LF'] = duracion_total
    act['LS'] = act['LF'] - act['dur']
    act['holgura'] = act['LS'] - act['ES']
    act['critica'] = "✅ SÍ" if act['holgura'] == 0 else "❌ NO"

# Mostrar tabla
print(f"\n⏱️ DURACIÓN TOTAL DEL PROYECTO: {duracion_total} días")

print(f"\n{'Act':<5} {'ACTIVIDAD':<25} {'DUR':>4} | {'ES':>4} {'EF':>4} | {'LS':>4} {'LF':>4} | {'HOLG':>4} | CRÍTICA")
print("-"*75)
for k in orden_actividades:
    v = actividades[k]
    print(f"{k:<5} {v['nombre']:<25} {v['dur']:4} | {v['ES']:4} {v['EF']:4} | {v['LS']:4} {v['LF']:4} | {v['holgura']:4} |  {v['critica']}")

# Ruta crítica
ruta_critica = [k for k in orden_actividades if actividades[k]['holgura'] == 0]
print(f"\n🔥 RUTA CRÍTICA: {' → '.join(ruta_critica)}")

# Análisis de escenario
print("\n🔄 ANÁLISIS DE ESCENARIO")
print("Si la actividad D se retrasa 5 días:")
print(f"→ El proyecto termina en {duracion_total + 5} días (en lugar de {duracion_total})")
print("→ Porque D está en la ruta crítica ⚠️")

print("\n✅ FIN DE CPM/PERT")
