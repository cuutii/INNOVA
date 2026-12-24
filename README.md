# INNOVA 🏢

**Consultora de Recursos HumanOS — sistema HRMS propio basado en [Horilla](https://github.com/horilla/horilla-hr).**

[![Pages](https://img.shields.io/badge/GitHub%20Pages-online-brightgreen)](https://cuutii.github.io/INNOVA/)
[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-green)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/docs-ES-yellow)](./DOCUMENTACION-HORILLA.md)

---

## 📖 Documentación

| Documento | Qué contiene |
|---|---|
| 🌐 **[Sitio web (GitHub Pages)](https://cuutii.github.io/INNOVA/)** | Toda la documentación en una página navegable |
| 📄 [DOCUMENTACION-HORILLA.md](./DOCUMENTACION-HORILLA.md) | Instalación, configuración, credenciales, personalización, comandos y problemas resueltos |
| 🗂️ [INVENTARIO.md](./INVENTARIO.md) | Control de discos, carpetas, archivos, software y servicios |

---

## 🚀 Acceso al sistema

| Dato | Valor |
|---|---|
| URL local | http://127.0.0.1:8001 |
| Usuario | `admin` |
| Contraseña | `horilla123` |
| Stack | Python 3.12 · Django 5.2 · SQLite |

> ⚠️ Credenciales de **desarrollo local**. Cambiar antes de cualquier uso real.

---

## 📁 Estructura

```
INNOVA/                  ← este repo (solo documentación)
├── README.md
├── DOCUMENTACION-HORILLA.md
├── INVENTARIO.md
└── docs/
    └── index.html       ← sitio de GitHub Pages

Proyecto predeterminado/
└── horilla-hr/          ← código fuente local (NO incluido en este repo)
```

---

## ⚙️ Arrancar el sistema en local

```powershell
cd "C:\Users\mpsan\OneDrive\Documentos\Proyecto predeterminado\horilla-hr"
.\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
```

---

*INNOVA — documentado, ordenado y publicado.* ✅
