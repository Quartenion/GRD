import requests
import csv
import urllib.parse

# --- CONFIGURACIÓN ---
# Buscamos "Celestial Atlas", "Zodiac" y "Star Chart" anteriores a 1920
# Esto nos dará mapas con dibujos artísticos de las constelaciones.
TEMA_BUSQUEDA = "(celestial atlas OR star chart OR zodiac) AND date:[1600 TO 1920]"
TOTAL_REGISTROS = 20
NOMBRE_CSV = "mapas_celestes_antiguos.csv"
# ---------------------

URL_SEARCH = "https://archive.org/advancedsearch.php"

def limpiar_texto(texto):
    if not texto: return ""
    return str(texto).replace('\n', ' ').replace('\r', '').replace('"', "'").replace(';', ',')

def obtener_cartas_celestes():
    print(f"✨ Buscando Atlas Celestes y Cartas del Zodiaco históricas...")
    
    # Filtramos por mediatype:image
    params = {
        'q': f'({TEMA_BUSQUEDA}) AND mediatype:(image)', 
        'fl[]': ['identifier', 'title', 'description', 'date', 'creator', 'subject'],
        'sort': 'downloads desc', # Los más famosos primero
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

    print(f"   -> Encontrados {len(items)} mapas antiguos.")

    with open(NOMBRE_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        # Usamos los campos estándar de Omeka
        writer.writerow(['dcterms:title', 'dcterms:description', 'dcterms:date', 'dcterms:identifier', 'media_url', 'dcterms:type', 'dcterms:subject', 'dcterms:format'])

        count = 0
        for item in items:
            identifier = item.get('identifier')
            if not identifier: continue

            # Obtenemos los archivos
            url_metadata = f"https://archive.org/metadata/{identifier}"
            
            try:
                meta_resp = requests.get(url_metadata, timeout=10)
                if meta_resp.status_code != 200: continue
                
                meta_data = meta_resp.json()
                files = meta_data.get('files', [])
                
                image_filename = ""
                
                # Buscamos la imagen más grande (JP2 o JPG)
                for file in files:
                    if file.get('name', '').lower().endswith('.jp2'):
                        image_filename = file['name']
                        break
                
                if not image_filename:
                    for file in files:
                        fname = file.get('name', '').lower()
                        if fname.endswith('.jpg') and '_thumb' not in fname:
                            image_filename = file['name']
                            break

                if image_filename:
                    safe_filename = urllib.parse.quote(image_filename)
                    media_url = f"https://archive.org/download/{identifier}/{safe_filename}"
                    
                    titulo = limpiar_texto(item.get('title', 'Carta Celeste'))
                    descripcion = limpiar_texto(item.get('description', 'Mapa antiguo de las constelaciones.'))
                    if len(descripcion) > 300: descripcion = descripcion[:300] + "..."
                    
                    fecha = item.get('date', 'Unknown')
                    
                    subjects_raw = item.get('subject', [])
                    if isinstance(subjects_raw, list):
                        subjects = "|".join([limpiar_texto(s) for s in subjects_raw])
                    else:
                        subjects = limpiar_texto(subjects_raw)

                    # Añadimos etiquetas clave
                    subjects = subjects + "|Celestial Atlas|History of Astronomy"

                    # Type = Image
                    writer.writerow([titulo, descripcion, fecha, identifier, media_url, "Image", subjects, "Historical Map"])
                    
                    count += 1
                    print(f"   [{count}] 📜 Encontrado: {titulo[:40]}...")
                
            except Exception:
                continue

    print(f"\n🌟 ¡LISTO! Archivo '{NOMBRE_CSV}' generado.")

if __name__ == "__main__":
    obtener_cartas_celestes()
