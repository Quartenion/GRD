# GRD · Gestión de Recursos Digitales

Prácticas de **Gestión de Recursos Digitales** (Grado en Ingeniería Informática, Universidad de Granada): modelado de metadatos con XML y creación de un repositorio digital con **Omeka S**.

| Carpeta | Qué hay |
|---|---|
| `ACTIVIDADES/` | Actividad de clase: DTD y XML de ejemplo para describir artículos de una biblioteca digital (`dlib`). |
| `P#1/` | **Práctica 1 · XML y DTD**: un catálogo de videojuegos (`videojuegos.xml`) validado con su DTD, más el seminario de XML. |
| `P#2/`, `P2/` | **Práctica 2 · Omeka**: los paquetes de Omeka (3.1 y 3.2) usados para montar la primera colección. |
| `P3/` | **Práctica 3 · repositorio de astronomía con Omeka S**. Instalación completa de Omeka S con módulos (importación CSV, mapas, IIIF, visor universal, navegación por facetas) y scripts en Python que recolectan contenido de la NASA, Internet Archive y mapas celestes históricos para importarlo de forma masiva. |

## Cómo ejecutarlo

### P#1 · XML

Para comprobar que el XML cumple su DTD:

```bash
xmllint --noout --valid "P#1/videojuegos.xml"
```

### P3 · Omeka S

Necesita Linux con **Apache** (con `mod_rewrite`), **PHP 7.4+**, **MySQL/MariaDB** y **Composer**. Los pasos detallados están en [`P3/TUTORIAL_CONFIGURACION.md`](P3/TUTORIAL_CONFIGURACION.md) y [`P3/GUIA_RAPIDA.md`](P3/GUIA_RAPIDA.md). En resumen:

1. Copia la carpeta `P3/` al directorio web de Apache (por ejemplo `/var/www/html/P3`).
2. Instala las dependencias de PHP:
   ```bash
   cd /var/www/html/P3
   composer install
   ```
3. Crea la base de datos y el fichero `config/database.ini` (no está en el repo) con sus credenciales:
   ```ini
   user     = "usuario"
   password = "contraseña"
   dbname   = "omeka"
   host     = "localhost"
   ```
   Para partir de los datos del proyecto, importa uno de los volcados incluidos:
   ```bash
   mysql -u <usuario> -p <base_de_datos> < datos_con_buscador.sql
   ```
4. Da permisos de escritura a Apache en `files/`:
   ```bash
   sudo chown -R www-data:www-data files/
   ```
5. Abre <http://localhost/P3> en el navegador.

Los scripts de recolección (`cosechador_nasa.py`, `cosechador_podcasts.py`, `mapas_celestes.py`…) generan los CSV que luego se cargan con el módulo **CSV Import**.

> La guía de `P3/` menciona el repositorio antiguo `Quartenion/P3`; ese proyecto ahora vive en esta carpeta.
