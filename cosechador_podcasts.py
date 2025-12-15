import requests
import csv
import time
import urllib.parse

# --- CONFIGURACIÓN ---
# He ampliado la búsqueda para que salgan más resultados (NASA, Space, Astronomy)
TEMA_BUSQUEDA = "astronomy space" 
TOTAL_REGISTROS = 100 
NOMBRE_CSV = "importacion_podcasts_archive.csv"
# ---------------------

URL_SEARCH = "https://archive.org/advancedsearch.php"

def limpiar_texto(texto):
    if not texto: return ""
    # Limpieza agresiva para evitar romper el CSV
    return str(texto).replace('\n', ' ').replace('\r', '').replace('"', "'").replace(';', ',')

def obtener_podcasts():
    print(f"🎙️  Conectando con Internet Archive para buscar audios sobre '{TEMA_BUSQUEDA}'...")
    
    # 1. Buscar los Ítems
    params = {
        'q': f'({TEMA_BUSQUEDA}) AND mediatype:(audio)', # Búsqueda más amplia
        'fl[]': ['identifier', 'title', 'description', 'date', 'creator', 'subject'],
        'sort': 'downloads desc',
        'rows': TOTAL_REGISTROS,
        'page': 1,
        'output': 'json'
    }
    
    try:
        response = requests.get(URL_SEARCH, params=params)
        datos = response.json()
        items = datos.get('response', {}).get('docs', [])
    except Exception as e:
        print(f"❌ Error crítico en la búsqueda: {e}")
        return

    print(f"   -> Se han encontrado {len(items)} candidatos. Analizando ficheros...")

    with open(NOMBRE_CSV, 'w', newline='', encoding='utf-8') as f:
        # QUOTE_ALL para evitar errores de columnas desplazadas
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        writer.writerow(['dcterms:title', 'dcterms:description', 'dcterms:date', 'dcterms:identifier', 'media_url', 'dcterms:type', 'dcterms:subject', 'dcterms:source', 'dcterms:creator'])

        count = 0
        for item in items:
            # --- CORRECCIÓN DEL ERROR ---
            # Usamos .get() para que no falle si falta el campo
            identifier = item.get('identifier')
            if not identifier:
                continue # Si no tiene ID, saltamos al siguiente sin romper nada
            # ----------------------------

            url_metadata = f"https://archive.org/metadata/{identifier}"
            
            try:
                meta_resp = requests.get(url_metadata, timeout=10)
                if meta_resp.status_code != 200: continue
                
                meta_data = meta_resp.json()
                files = meta_data.get('files', [])
                
                mp3_filename = ""
                # Prioridad: MP3 > OGG
                for file in files:
                    if file.get('name', '').lower().endswith('.mp3'):
                        mp3_filename = file['name']
                        break
                
                if not mp3_filename:
                    for file in files:
                        if file.get('name', '').lower().endswith('.ogg'):
                            mp3_filename = file['name']
                            break
                
                if mp3_filename:
                    # Codificar URL (espacios -> %20)
                    safe_filename = urllib.parse.quote(mp3_filename)
                    media_url = f"https://archive.org/download/{identifier}/{safe_filename}"
                    
                    # Preparar datos
                    titulo = limpiar_texto(item.get('title', 'Audio sin título'))
                    descripcion = limpiar_texto(item.get('description', ''))
                    if len(descripcion) > 300: descripcion = descripcion[:300] + "..." # Acortar descripciones gigantes
                    
                    fecha = item.get('date', '')[:10]
                    creator = limpiar_texto(item.get('creator', 'Internet Archive'))
                    
                    subjects_raw = item.get('subject', [])
                    if isinstance(subjects_raw, list):
                        subjects = "|".join([limpiar_texto(s) for s in subjects_raw])
                    else:
                        subjects = limpiar_texto(subjects_raw)

                    # --- AQUÍ ESTÁ EL CAMBIO ---
                    # Cambiado "Sound" por "Podcast"
                    writer.writerow([titulo, descripcion, fecha, identifier, media_url, "Podcast", subjects, "Internet Archive", creator])
                    
                    count += 1
                    # Imprimir cada 5 para no llenar la pantalla
                    if count % 5 == 0:
                        print(f"   [{count}] ✅ Procesado: {titulo[:40]}...")
                
            except Exception:
                continue
            
            #time.sleep(0.1) # Muy rápido

    print(f"\n🎉 ¡TERMINADO! Archivo '{NOMBRE_CSV}' generado con {count} audios válidos.")

if __name__ == "__main__":
    obtener_podcasts()