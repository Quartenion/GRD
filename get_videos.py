import requests
import csv
import urllib.parse

# --- CONFIGURACIÓN ---
TEMA_BUSQUEDA = "NASA space journey" # Palabras clave
TOTAL_REGISTROS = 50  # ⚠️ LOS VIDEOS PESAN MUCHO. Mejor empezar con 50 para no bloquear tu servidor.
NOMBRE_CSV = "videos_nasa_archive.csv"
# ---------------------

URL_SEARCH = "https://archive.org/advancedsearch.php"

def limpiar_texto(texto):
    if not texto: return ""
    return str(texto).replace('\n', ' ').replace('\r', '').replace('"', "'").replace(';', ',')

def obtener_videos():
    print(f"🎬 Buscando vídeos sobre '{TEMA_BUSQUEDA}' en Internet Archive...")
    print("   (Esto buscará archivos .mp4 reales para tu biblioteca)")

    # 1. Buscar los Ítems (Filtramos por mediatype:movies)
    params = {
        'q': f'({TEMA_BUSQUEDA}) AND mediatype:(movies)', 
        'fl[]': ['identifier', 'title', 'description', 'date', 'creator', 'subject'],
        'sort': 'downloads desc', # Los más populares primero
        'rows': TOTAL_REGISTROS,
        'page': 1,
        'output': 'json'
    }
    
    try:
        response = requests.get(URL_SEARCH, params=params)
        datos = response.json()
        items = datos.get('response', {}).get('docs', [])
    except Exception as e:
        print(f"❌ Error buscando: {e}")
        return

    print(f"   -> Encontrados {len(items)} candidatos. Buscando ficheros MP4...")

    with open(NOMBRE_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        # Cabeceras
        writer.writerow(['dcterms:title', 'dcterms:description', 'dcterms:date', 'dcterms:identifier', 'media_url', 'dcterms:type', 'dcterms:subject', 'dcterms:source'])

        count = 0
        for item in items:
            identifier = item.get('identifier')
            if not identifier: continue

            # Pedimos los metadatos de los archivos
            url_metadata = f"https://archive.org/metadata/{identifier}"
            
            try:
                meta_resp = requests.get(url_metadata, timeout=10)
                if meta_resp.status_code != 200: continue
                
                meta_data = meta_resp.json()
                files = meta_data.get('files', [])
                
                video_filename = ""
                
                # Buscamos específicamente MP4 (formato H.264) que es el estándar web
                for file in files:
                    fname = file.get('name', '').lower()
                    if fname.endswith('.mp4') and 'h.264' in file.get('format', '').lower():
                        video_filename = file['name']
                        break
                
                # Si no hay H.264, vale cualquier MP4
                if not video_filename:
                    for file in files:
                        if file.get('name', '').lower().endswith('.mp4'):
                            video_filename = file['name']
                            break

                if video_filename:
                    # Construimos la URL de descarga directa
                    safe_filename = urllib.parse.quote(video_filename)
                    media_url = f"https://archive.org/download/{identifier}/{safe_filename}"
                    
                    # Limpieza de datos
                    titulo = limpiar_texto(item.get('title', 'Video sin título'))
                    descripcion = limpiar_texto(item.get('description', ''))
                    if len(descripcion) > 300: descripcion = descripcion[:300] + "..."
                    
                    fecha = item.get('date', '')[:10]
                    
                    subjects_raw = item.get('subject', [])
                    if isinstance(subjects_raw, list):
                        subjects = "|".join([limpiar_texto(s) for s in subjects_raw])
                    else:
                        subjects = limpiar_texto(subjects_raw)

                    # Escribimos fila (Type = Moving Image)
                    writer.writerow([titulo, descripcion, fecha, identifier, media_url, "Moving Image", subjects, "NASA Archive"])
                    
                    count += 1
                    if count % 5 == 0:
                        print(f"   [{count}] 🎥 Procesado: {titulo[:30]}...")
                
            except Exception:
                continue

    print(f"\n🎉 ¡HECHO! Archivo '{NOMBRE_CSV}' generado con {count} vídeos.")
    print("⚠️  AVISO: Los vídeos pesan mucho. Si la importación falla por 'Time Out', reduce el número de registros o impórtalos de 10 en 10.")

if __name__ == "__main__":
    obtener_videos()