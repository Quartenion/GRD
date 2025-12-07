# Guía Rápida de Comandos - Proyecto P3

## 🚀 Inicio Rápido

### Primera vez configurando el proyecto

```bash
# 1. Clonar el repositorio
git clone https://github.com/Quartenion/P3.git
cd P3

# 2. Instalar dependencias
composer install

# 3. Configurar base de datos
cp config/database.ini.example config/database.ini
nano config/database.ini  # Edita con tus credenciales

# 4. Establecer permisos
sudo chown -R www-data:www-data files/ logs/
sudo chmod -R 775 files/ logs/

# 5. Reiniciar servidor web
sudo service apache2 restart
```

## 📥 Obtener Cambios del Repositorio

```bash
# Actualizar tu copia local
git pull origin main
```

## 💾 Guardar y Subir Cambios

```bash
# Ver qué archivos han cambiado
git status

# Añadir archivos específicos
git add archivo1.php archivo2.php

# O añadir todos los cambios
git add .

# Hacer commit con mensaje descriptivo
git commit -m "Descripción clara de los cambios"

# Subir al repositorio
git push origin main
```

## 🔀 Trabajar con Ramas

```bash
# Crear nueva rama
git checkout -b feature/mi-nueva-funcionalidad

# Ver todas las ramas
git branch -a

# Cambiar de rama
git checkout nombre-de-rama

# Subir rama al repositorio
git push origin nombre-de-rama

# Fusionar cambios de main en tu rama
git checkout main
git pull origin main
git checkout feature/mi-nueva-funcionalidad
git merge main
```

## 🔧 Comandos de Mantenimiento

```bash
# Ver logs de Omeka
tail -f logs/application.log

# Ver logs de Apache
sudo tail -f /var/log/apache2/error.log

# Reiniciar Apache
sudo service apache2 restart

# Reiniciar MySQL
sudo service mysql restart

# Verificar estado de servicios
sudo service apache2 status
sudo service mysql status
```

## 🗄️ Base de Datos

```bash
# Hacer backup
mysqldump -u omeka_user -p omeka_p3 > backup_$(date +%Y%m%d).sql

# Restaurar backup
mysql -u omeka_user -p omeka_p3 < backup_20231207.sql

# Acceder a MySQL
sudo mysql -u root -p
```

## 🐛 Solución Rápida de Problemas

```bash
# Limpiar caché de Composer
composer clear-cache
composer install

# Verificar permisos
ls -la files/
ls -la logs/

# Restablecer permisos
sudo chown -R www-data:www-data files/ logs/
sudo chmod -R 775 files/ logs/

# Verificar configuración de PHP
php -i | grep memory_limit
php -i | grep upload_max_filesize

# Ver versión de ImageMagick
convert --version
```

## 📋 Checklist Antes de Subir Cambios

- [ ] He probado los cambios localmente
- [ ] No hay errores en los logs
- [ ] He actualizado la documentación si es necesario
- [ ] El commit tiene un mensaje descriptivo
- [ ] No estoy subiendo archivos sensibles (database.ini, etc.)
- [ ] He sincronizado con la rama main antes de subir

## ⚠️ Archivos que NUNCA debes subir

- `config/database.ini` (credenciales de base de datos)
- `files/*` (archivos subidos por usuarios)
- `logs/*` (archivos de log)
- `.env` (variables de entorno)

## 🆘 Comandos de Emergencia

```bash
# Deshacer último commit (mantiene cambios)
git reset --soft HEAD~1

# Descartar todos los cambios locales
git reset --hard HEAD

# Ver diferencias antes de commit
git diff

# Ver historial de commits
git log --oneline

# Volver a un commit específico
git checkout [hash-del-commit]
```

## 📞 URLs Importantes

- **Admin**: http://localhost/P3/admin
- **Sitio público**: http://localhost/P3
- **Repositorio**: https://github.com/Quartenion/P3

---

**Para más detalles, consulta [TUTORIAL_CONFIGURACION.md](TUTORIAL_CONFIGURACION.md)**
