import requests
import csv
import time

# --- CONFIGURACIÓN ---
TEMA_BUSQUEDA = "galaxy"
TOTAL_REGISTROS = 100
NOMBRE_CSV = "importacion_masiva_nasa_v2.csv" # Nombre nuevo
# ---------------------

URL_API = "https://images-api.nasa.gov/search"

def limpiar_texto(texto):
    """Elimina saltos de línea y caracteres que rompen el CSV"""
    if not texto: return ""
    # Reemplaza saltos de línea por espacios y comillas dobles por simples
    return str(texto).replace('\n', ' ').replace('\r', '').replace('"', "'").replace(';', ',')

def obtener_datos():
    registros_procesados = 0
    pagina = 1
    
    # Usamos QUOTE_ALL para obligar a que todo vaya entre comillas (más seguro)
    with open(NOMBRE_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        
        # Cabeceras
        writer.writerow(['dcterms:title', 'dcterms:description', 'dcterms:date', 'dcterms:identifier', 'media_url', 'dcterms:type', 'dcterms:subject', 'dcterms:source'])

        print(f"🚀 Iniciando cosecha V2 (Modo Limpieza) de {TOTAL_REGISTROS} registros...")

        while registros_procesados < TOTAL_REGISTROS:
            params = {
                'q': TEMA_BUSQUEDA,
                'media_type': 'image,audio',
                'page': pagina
            }
            
            try:
                response = requests.get(URL_API, params=params, timeout=10)
            except:
                print("Timeout o error de red. Reintentando...")
                time.sleep(2)
                continue
            
            if response.status_code != 200:
                break

            items = response.json().get('collection', {}).get('items', [])
            if not items: break

            for item in items:
                if registros_procesados >= TOTAL_REGISTROS: break

                try:
                    data = item['data'][0]
                    links = item.get('links', [])
                    
                    # 1. Limpieza agresiva de datos
                    titulo = limpiar_texto(data.get('title', 'Sin título'))
                    descripcion = limpiar_texto(data.get('description', 'Sin descripción'))
                    fecha = data.get('date_created', '')[:10]
                    nasa_id = limpiar_texto(data.get('nasa_id', ''))
                    
                    # Keywords con separador seguro
                    keywords_raw = data.get('keywords', [])
                    keywords = "|".join([limpiar_texto(k) for k in keywords_raw]) if keywords_raw else "Astronomy"
                    
                    # URL
                    media_url = ""
                    if links:
                        media_url = links[0]['href'] 
                    
                    # Descartar si no hay imagen (para evitar errores 404)
                    if not media_url: continue

                    tipo = "Image" if data['media_type'] == "image" else "Sound"

                    writer.writerow([titulo, descripcion, fecha, nasa_id, media_url, tipo, keywords, "NASA Image Library"])
                    registros_procesados += 1
                    
                except Exception:
                    continue

            print(f"   -> Página {pagina} procesada. Total: {registros_procesados}")
            pagina += 1
            # Sin sleep o muy corto para ir rápido
            
    print(f"\n✅ ¡LISTO! Archivo generado: {NOMBRE_CSV}")

if __name__ == "__main__":
    obtener_datos()
