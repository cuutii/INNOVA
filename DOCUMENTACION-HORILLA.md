# 📋 Documentación — Proyecto Horilla HR (base para RRHH personalizado)

> Documentación de toda la instalación, configuración y personalización realizada.
> Fecha: 23/12/2026 · Proyecto: **Horilla HR v2.6.4**

---

## 1. ¿Qué es y por qué este proyecto?

**Horilla HR** es un sistema de Recursos Humanos open source (LGPL-2.1, ~1.6k ⭐ en GitHub) que cubre
todo el ciclo del empleado: empleados, asistencia, vacaciones, nómina, reclutamiento, onboarding,
performance, proyectos, assets, helpdesk y reportes.

### Comparativa de repos evaluados

| Repo | ⭐ | Stack | Decisión |
|---|---|---|---|
| frappe/hrms | 9.3k | Python/Frappe | ❌ Descartado: necesita Docker/WSL + MariaDB + Redis (pesado en Windows) |
| **horilla/horilla-hr** | 1.6k | Python/Django | ✅ **Elegido**: Django + SQLite, corre nativo en Windows, muy activo |
| orangehrm/orangehrm | 1.2k | PHP | ❌ Requiere Apache/Nginx + MySQL |
| gamonoid/icehrm | 744 | PHP/JS | ❌ Mismo motivo |
| CybroOdoo/OpenHRMS | 170 | Odoo | ❌ Requiere Odoo completo |

---

## 2. Estructura del proyecto

```
C:\Users\mpsan\OneDrive\Documentos\Proyecto predeterminado\
├── DOCUMENTACION-HORILLA.md   ← este archivo
└── horilla-hr\                ← repo clonado (upstream: horilla/horilla-hr)
    ├── manage.py
    ├── .env                   ← NUESTRA configuración (no subir a git)
    ├── horilla.sqlite3        ← base de datos local
    ├── venv\                  ← entorno virtual Python 3.12
    ├── horilla\               ← settings del proyecto (settings/base.py)
    ├── horilla_theme\         ← app de temas/marca/estilos (principal punto de personalización)
    ├── employee\ attendance\ leave\ payroll\ recruitment\ ...  ← módulos funcionales
    └── static\ / staticfiles\ ← assets CSS/JS/imágenes
```

---

## 3. Instalación (pasos ejecutados)

### 3.1 Python
- Instalado con winget: `winget install --id Python.Python.3.12 -e --silent`
- Versión: **Python 3.12.10** (Horilla soporta 3.12–3.14; **no** 3.15 por spacy)

### 3.2 Clonado
```powershell
git clone --depth 1 https://github.com/horilla/horilla-hr.git
```

### 3.3 Entorno virtual + dependencias
```powershell
cd horilla-hr
python -m venv venv
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```
> Nota: las dependencias incluyen Django 5.2, spacy, pandas, opencv, PyMuPDF, etc.
> El upgrade de pip ANTES de instalar es obligatorio (si no, intenta compilar desde fuente).

### 3.4 Configuración `.env`
Creado desde `.env.dist` con estos cambios:

| Variable | Valor | Motivo |
|---|---|---|
| `SECRET_KEY` | aleatorio (generado con Django) | Seguridad |
| `TIME_ZONE` | `America/Argentina/Rio_Gallegos` | Zona horaria de Argentina |
| `DB_ENGINE` | `django.db.backends.sqlite3` | Sin instalar PostgreSQL |
| `DB_NAME` | `horilla.sqlite3` | Archivo local |
| `DATABASE_URL` | comentado | Se usa SQLite en su lugar |
| `REDIS_URL` | comentado | Redis opcional con runserver/SQLite |
| `HORILLA_REGISTRATION` | `False` | Salta registro externo |
| `HORILLA_TELEMETRY` / `HORILLA_VERSION_CHECK` | `0` | Sin telemetría |
| `DB_INIT_PASSWORD` | `horilla-local-dev` | Contraseña de inicialización de BD |

### 3.5 Base de datos
```powershell
.\venv\Scripts\python.exe manage.py migrate          # 334 migraciones ✅
.\venv\Scripts\python.exe manage.py collectstatic --noinput   # 5.338 archivos ✅
.\venv\Scripts\python.exe manage.py compilemessages  # ⚠️ falla sin GNU gettext (no crítico)
```

### 3.6 Servidor
```powershell
.\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
```
> ⚠️ **El puerto 8000 NO se puede usar**: lo ocupan Docker Desktop y wslrelay en esta máquina.
> Por eso el servidor corre en el **8001**.

---

## 4. Credenciales y acceso

| Dato | Valor |
|---|---|
| URL | **http://127.0.0.1:8001** |
| Usuario admin | `admin` |
| Contraseña admin | `horilla123` |
| Contraseña de inicialización de BD | `horilla-local-dev` |

> ⚠️ Cambiar la contraseña del admin antes de usar esto en producción.

---

## 5. Asistente de setup completado

| Paso | Datos cargados |
|---|---|
| 1. Sign Up | Maximo Cuti · cuutii@users.noreply.github.com · usuario `admin` · Badge `EMP-001` |
| 2. Company | ~~Cuti Tech~~ → **INNOVA** (renombrada el 24/12/2026) · El Calafate, Santa Cruz, Argentina · CP 9410 · Argentina |
| 3. Department | `Tecnología`, `Administración` |
| 4. Job Position | `Desarrollador` (Tecnología), `Administrativo` (Administración) |

Quedaron pendientes en el checklist del dashboard: **Shift (horarios), Shift Schedule, Work Type, Mail Server**.

---

## 6. Puntos de personalización (mapa)

| Qué personalizar | Dónde |
|---|---|
| **Marca blanca** (nombre/logo/favicon de la empresa) | `.env` → `WHITE_LABELLING=True` → contexto `base.context_processors.white_labelling_company` (en `horilla/settings/base.py:347,460`) |
| **Temas y colores** (13 temas ya creados) | App `horilla_theme` → modelo `CompanyTheme` · comando `manage.py create_default_themes` |
| **Logo por defecto** | `horilla_theme/static/horilla_theme/assets/img/logo.svg` |
| **CSS / estilos globales** | `horilla_theme/static/horilla_theme/assets/css/` (Tailwind: `global.css`, `dark.css`) · `static/src/scss/` |
| **JS global** | `horilla_theme/static/horilla_theme/assets/js/global.js`, `tailwind.config.js` |
| **Plantillas / layout** | `horilla_theme/templates/` (navbar, login, base) |
| **Módulos funcionales** | Carpetas en la raíz: `employee`, `attendance`, `leave`, `payroll`, `recruitment`, `pms`, `project`, `helpdesk`... |
| **Zona horaria / formato** | `.env` → `TIME_ZONE` |
| **Idioma** | Settings Django (`LANGUAGE_CODE`) — requiere `compilemessages` (ver sección 8) |
| **API REST** | App `horilla_api` (documentación en `horilla_api/README_API_DOCS.md`) |

---

## 7. Comandos útiles

```powershell
cd "C:\Users\mpsan\OneDrive\Documentos\Proyecto predeterminado\horilla-hr"

# Arrancar el servidor
.\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001

# Migraciones (tras actualizar el repo)
.\venv\Scripts\python.exe manage.py migrate

# Crear superusuario manual
.\venv\Scripts\python.exe manage.py createsuperuser

# Consola Django
.\venv\Scripts\python.exe manage.py shell

# Resetear la BD (borrar y recrear)
Remove-Item horilla.sqlite3
.\venv\Scripts\python.exe manage.py migrate

# Tests
.\venv\Scripts\python.exe manage.py test
```

---

## 8. Problemas conocidos y soluciones

| Problema | Solución |
|---|---|
| `python` abre la Microsoft Store | Usar la ruta completa o recargar PATH: `$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")` |
| Puerto 8000 no responde (curl `000` / empty reply) | Docker/WSL lo ocupan → usar **8001** |
| `migrate` se corta sin error visible | Relanzarlo (continúa donde estaba); verificar con `showmigrations` que no queden `[ ]` |
| `compilemessages`: "Can't find msgfmt" | Falta GNU gettext 0.19+ en Windows. No crítico: solo afecta traducciones. Instalar con `winget install -e --id GNutools.GnuWin32.Make` + gettext, o ignorar |
| Error de proxy al instalar modelos spacy | El modelo `en_core_web_sm` se baja de GitHub releases; tras un proxy puede fallar la línea 154 de `requirements.txt` |
| Archivos estáticos duplicados (`pipeline.js`, `candidate.js`) | Aviso inofensivo de collectstatic; se queda con la primera copia |

---

## 9. Marca INNOVA aplicada (24/12/2026) ✅

Se personalizó el sistema con la identidad de **INNOVA** (consultora de RRHH):

| Qué | Cómo se hizo |
|---|---|
| **Nombre** | Empresa renombrada de "Cuti Tech" → **INNOVA** (conservó empleados, dep. y puestos) |
| **White Labelling** | `.env` → `WHITE_LABELLING=True` → títulos ahora dicen "INNOVA Dashboard" |
| **Logo** | Monograma "IN" generado con Pillow (`scripts/apply-brand-innova.py` + `assets/innova-logo.png`) → subido como icono de empresa (`base/company/innova-logo-*.png`) |
| **Colores** | Tema **"INNOVA Navy Teal"** creado y configurado como default: azul corporativo `#0F3F73` + turquesa `#1BB5A4` |
| **Asignación** | `CompanyTheme` → empresa INNOVA usa el tema INNOVA |

**Paleta INNOVA:**
- Primaria (azul): `#0F3F73` (900) → `#f1f7ff` (50), botones `#0b6fd4` (600)
- Secundaria (turquesa): `#10514d` (900) → `#effcf9` (50), acentos `#1bb5a4` (500)

**Archivos del proceso:**
- `scripts/apply-brand-innova.py` — script reproducible (renombrar empresa, subir logo, crear tema)
- `assets/innova-logo.png` — logo fuente

> Pendiente de nivel 2: quedarán textos "Horilla" puntuales (checklist del dashboard, footer de versiones).

---

## 10. Selector de idioma (Español) ✅ (24/12/2026)

Se habilitó el cambio de idioma a **español** en la aplicación:

| Paso | Qué se hizo |
|---|---|
| **1. GNU gettext** | Instalado `mlocati.GetText` v1.0 (gettext moderno) vía winget → `msgfmt` en `%LOCALAPPDATA%\Programs\gettext-iconv\bin` |
| **2. Compilar traducciones** | `manage.py compilemessages` → **1315 archivos `.mo`** compilados (es incluido: `horilla/locale/es/`, `notifications/locale/es/`) |
| **3. Habilitar idiomas** | `CompanyLanguageSetting` de la empresa INNOVA → `["es", "en"]` (script `scripts/enable-languages.py`) |
| **4. Seleccionar empresa** | El selector del navbar **solo aparece** si la sesión tiene una empresa concreta seleccionada (no "All companies") → clic en "INNOVA" en el selector de empresas |
| **5. Cambiar idioma** | Botón **globo terráqueo** (barra superior) → **Español** → toda la UI cambia (Panel, Empleado, Asistencia, Nómina, Reclutamiento…) |

**Notas importantes:**
- `DefaultLanguageMiddleware` ignora el `Accept-Language` del navegador: solo elige idioma la cookie de `set_language` (o `LANGUAGE_CODE` por defecto = `en-us`).
- Las traducciones se guardan en cookie, así que el cambio persiste entre sesiones.
- Textos sin traducir quedan en inglés (p. ej. "CHECKED IN TODAY", "Projekt"); el traductor es la comunidad de Horilla.

**Requisito en otra máquina:** instalar gettext moderno y re-ejecutar:
```powershell
winget install --id mlocati.GetText -e
$env:Path = "$env:LOCALAPPDATA\Programs\gettext-iconv\bin;" + $env:Path
cd horilla-hr
.\venv\Scripts\python.exe manage.py compilemessages
.\venv\Scripts\python.exe ..\INNOVA\scripts\enable-languages.py
```

---

## 11. Próximos pasos pendientes

- [x] ~~Personalizar marca~~ ✅ hecho (sección 9)
- [x] ~~Selector de idioma (Español)~~ ✅ hecho (sección 10)
- [x] ~~Completar checklist: Shift, Shift Schedule, Work Type, Mail Server~~ ✅ hecho (Fase 1)
- [x] ~~Cultura/Comunicación: anuncios~~ ✅ hecho (Fase 3-4)
- [x] ~~Asistente IA (Sammy)~~ ✅ hecho (sección 12)
- [ ] Elegir tema de colores en Settings → Themes (ya está el INNOVA Navy Teal como default)
- [ ] Cambiar contraseña de `admin`
- [ ] (Opcional) Cargar datos demo: botón **Load Demo Data** en el login
- [ ] (Nivel 2) Reemplazar textos restantes "Horilla" por "INNOVA"

---

## 12. Fase 5: Asistente IA "Sammy" ✅ (26/12/2026)

### Descripción
Chat con inteligencia artificial integrado al sistema, al estilo de "Sammy" de Humand.
Usa **Ollama + Qwen3:8b** corriendo localmente en la PC (sin datos en la nube).

### Archivos creados/modificados

| Archivo | Acción |
|---|---|
| `horilla-hr/base/ai_assistant.py` | **Nuevo** — Views (página + API endpoint) |
| `horilla-hr/base/templates/base/ai_assistant/chat.html` | **Nuevo** — Interfaz del chat |
| `horilla-hr/base/urls.py` | **Modificado** — Agregadas 2 URLs |
| `horilla-hr/horilla_theme/templates/horilla_theme/components/sidebar/top_menu.html` | **Modificado** — Enlace "Sammy IA" en sidebar |
| `horilla-hr/templates/sidebar.html` | **Modificado** — (sidebar alternativo, también tiene enlace) |

### URLs
- `/ai-assistant/` — Página del chat (requiere login)
- `/ai-assistant/chat/` — API POST para enviar/recibir mensajes

### Cómo funciona
1. El empleado hace clic en "🤖 Sammy IA" en el sidebar
2. Escribe su pregunta (Enter para enviar)
3. Django envía el mensaje a Ollama (127.0.0.1:11434) con un system prompt
4. Ollama responde con qwen3:8b (8B params, corre en GPU Radeon RX 580)
5. La respuesta se muestra en el chat con animación de "escribiendo..."

### System Prompt
El asistente está configurado con:
- Nombre: Sammy
- Idioma: español rioplatense
- Contexto: turnos, contratos, vacaciones, asistencia de INNOVA
- Restricción: solo temas de RRHH

### Requisitos
- **Ollama corriendo**: `ollama serve` (puerto 11434)
- **Modelo instalado**: `qwen3:8b` (4.9 GB, en D:\ollama_models)
- **GPU**: Radeon RX 580 (8 GB) vía Vulkan

### Solución de problemas
- Si Ollama no corre: `Start-Process "C:\Users\mpsan\AppData\Local\Programs\Ollama\ollama.exe" -ArgumentList "serve" -WindowStyle Hidden`
- Si el chat no responde: verificar que Ollama esté activo con `Invoke-WebRequest http://127.0.0.1:11434/api/tags`
