import requests
import csv
import urllib.parse

# --- CONFIGURACIÓN ---
# Buscamos mapas planetarios, cartas estelares, geología de la luna, etc.
TEMA_BUSQUEDA = "(map OR chart) AND (planetary OR moon OR mars OR star)"
TOTAL_REGISTROS = 30  # Los mapas suelen ser imágenes MUY grandes
NOMBRE_CSV = "mapas_astronomicos.csv"
# ---------------------

URL_SEARCH = "https://archive.org/advancedsearch.php"

def limpiar_texto(texto):
    if not texto: return ""
    return str(texto).replace('\n', ' ').replace('\r', '').replace('"', "'").replace(';', ',')

def obtener_mapas():
    print(f"🗺️  Buscando mapas astronómicos y cartas estelares...")
    
    # Filtramos por mediatype:image y subject:map
    params = {
        'q': f'({TEMA_BUSQUEDA}) AND mediatype:(image)', 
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
        print(f"❌ Error buscando: {e}")
        return

    print(f"   -> Encontrados {len(items)} mapas candidatos. Buscando imágenes HD...")

    with open(NOMBRE_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        writer.writerow(['dcterms:title', 'dcterms:description', 'dcterms:date', 'dcterms:identifier', 'media_url', 'dcterms:type', 'dcterms:subject', 'dcterms:format'])

        count = 0
        for item in items:
            identifier = item.get('identifier')
            if not identifier: continue

            url_metadata = f"https://archive.org/metadata/{identifier}"
            
            try:
                meta_resp = requests.get(url_metadata, timeout=10)
                if meta_resp.status_code != 200: continue
                
                meta_data = meta_resp.json()
                files = meta_data.get('files', [])
                
                image_filename = ""
                
                # ESTRATEGIA PARA ENCONTRAR LA MEJOR IMAGEN
                # 1. Buscamos JP2 (JPEG 2000) que suele ser la de mayor calidad para mapas
                for file in files:
                    if file.get('name', '').lower().endswith('.jp2'):
                        image_filename = file['name']
                        break
                
                # 2. Si no, buscamos JPG original (evitando _thumb)
                if not image_filename:
                    for file in files:
                        fname = file.get('name', '').lower()
                        if fname.endswith('.jpg') and '_thumb' not in fname:
                            image_filename = file['name']
                            break
                            
                # 3. Si no, PNG
                if not image_filename:
                    for file in files:
                        if file.get('name', '').lower().endswith('.png'):
                            image_filename = file['name']
                            break

                if image_filename:
                    safe_filename = urllib.parse.quote(image_filename)
                    media_url = f"https://archive.org/download/{identifier}/{safe_filename}"
                    
                    titulo = limpiar_texto(item.get('title', 'Mapa sin título'))
                    descripcion = limpiar_texto(item.get('description', 'Mapa astronómico'))
                    if len(descripcion) > 300: descripcion = descripcion[:300] + "..."
                    
                    fecha = item.get('date', '')[:10]
                    
                    subjects_raw = item.get('subject', [])
                    if isinstance(subjects_raw, list):
                        subjects = "|".join([limpiar_texto(s) for s in subjects_raw])
                    else:
                        subjects = limpiar_texto(subjects_raw)

                    # Añadimos "Map" a los sujetos para poder filtrarlos luego
                    subjects = subjects + "|Map"

                    # Type = Image
                    writer.writerow([titulo, descripcion, fecha, identifier, media_url, "Image", subjects, "Digital Map"])
                    
                    count += 1
                    if count % 5 == 0:
                        print(f"   [{count}] 🗺️  Procesado: {titulo[:30]}...")
                
            except Exception:
                continue

    print(f"\n🎉 ¡LISTO! Archivo '{NOMBRE_CSV}' generado con {count} mapas.")

if __name__ == "__main__":
    obtener_mapas()
