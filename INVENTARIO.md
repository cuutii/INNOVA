# 🗂️ INVENTARIO — Discos, carpetas y archivos (orden y control)

> Registro de todo lo creado/uso en esta máquina para el proyecto **INNOVA**.
> Última actualización: 23/12/2026

---

## 1. Discos disponibles en la máquina

| Disco | Uso actual | Libre | Estado / uso en el proyecto |
|---|---|---|---|
| **C:** | 179,4 GB usados | 296,3 GB | ✅ **Disco del sistema** — aquí vive todo el proyecto (OneDrive), Python y el entorno virtual |
| **D:** | 25,4 GB usados | 207,5 GB | ⬜ Sin uso en el proyecto — candidato a futuras copias/backups locales |
| **E:** | 11,8 GB usados | 3.714,2 GB | ⬜ Disco de datos grande — ideal para backups pesados (BD, media, imágenes) en el futuro |

---

## 2. Mapa de carpetas del proyecto

```
C:\  (OneDrive — sincronizado con la nube)
└── Users\mpsan\OneDrive\Documentos\Proyecto predeterminado\
    │
    ├── 📁 INNOVA\                        ← REPO SUBIDO A GITHUB (documentación + Pages)
    │   ├── README.md                     ← presentación del repo
    │   ├── DOCUMENTACION-HORILLA.md      ← documentación completa de la instalación
    │   ├── INVENTARIO.md                 ← este archivo
    │   └── 📁 docs\
    │       └── index.html                ← página de GitHub Pages (sitio web)
    │
    └── 📁 horilla-hr\                    ← código fuente (NO se sube a GitHub)
        ├── .env                          ← configuración local (SECRET_KEY, BD, zona horaria)
        ├── horilla.sqlite3               ← base de datos SQLite
        ├── 📁 venv\                      ← Python 3.12 + dependencias
        ├── 📁 staticfiles\               ← estáticos compilados (collectstatic)
        ├── 📁 media\                     ← archivos subidos por el sistema
        ├── 📁 horilla\                   ← settings del proyecto
        ├── 📁 horilla_theme\             ← tema/marca/estilos (personalización)
        └── 📁 employee\ attendance\ leave\ payroll\ recruitment\ ...  ← módulos RRHH
```

---

## 3. Archivos clave creados (control de cambios)

| Archivo | Propósito | Subido a GitHub |
|---|---|---|
| `INNOVA\README.md` | Presentación del repo | ✅ Sí |
| `INNOVA\DOCUMENTACION-HORILLA.md` | Documentación completa paso a paso | ✅ Sí |
| `INNOVA\INVENTARIO.md` | Este control de orden | ✅ Sí |
| `INNOVA\docs\index.html` | Sitio de GitHub Pages | ✅ Sí |
| `INNOVA\scripts\apply-brand-innova.py` | Script reproducible de la marca INNOVA | ✅ Sí |
| `INNOVA\scripts\enable-languages.py` | Habilita español+inglés en la empresa | ✅ Sí |
| `INNOVA\assets\innova-logo.png` | Logo fuente INNOVA (monograma "IN") | ✅ Sí |
| `horilla-hr\.env` | Credenciales y config local | ❌ NO (nunca subir credenciales) |
| `horilla-hr\horilla.sqlite3` | Base de datos | ❌ NO (datos locales) |
| `horilla-hr\innova-logo.png` | Logo usado para subirlo como icono de empresa | ❌ NO |
| `horilla-hr\media\base\company\innova-logo-*.png` | Icono de empresa subido (lo usa el login) | ❌ NO |
| `horilla-hr\venv\` | Entorno virtual (~2 GB) | ❌ NO (se regenera con pip) |

---

## 4. Software instalado en la máquina

| Software | Versión | Cómo se instaló | Dónde vive |
|---|---|---|---|
| Python | 3.12.10 | `winget install Python.Python.3.12` | `C:\Users\mpsan\AppData\Local\Programs\Python\Python312\` |
| pip | 26.3.1 | upgrade dentro del venv | `horilla-hr\venv\` |
| Git | (ya instalado) | — | sistema |
| GitHub CLI (`gh`) | (ya instalado, logueado como `cuutii`) | — | sistema |

---

## 5. Cuentas y servicios

| Servicio | Cuenta | Uso |
|---|---|---|
| GitHub | `cuutii` | Repo **INNOVA** + GitHub Pages |
| GitHub Pages | `cuutii.github.io/INNOVA` | Sitio web de documentación |

---

## 6. Procesos / puertos

| Proceso | Puerto | Nota |
|---|---|---|
| Django (`manage.py runserver`) | **127.0.0.1:8001** | ⚠️ El 8000 lo ocupan Docker Desktop y wslrelay |
| Docker Desktop | 8000 (backend) | Existe en la máquina, conflicto de puerto |
| WSL relay | 8000 | Existe en la máquina, conflicto de puerto |

---

## 7. Regla de orden del proyecto

1. **Todo documento nuevo del proyecto** → dentro de `INNOVA\`
2. **Credenciales o datos sensibles** → solo en `.env` local, **jamás** en GitHub
3. **Este inventario** se actualiza cada vez que se cree una carpeta, archivo o servicio nuevo
4. El código de Horilla (`horilla-hr\`) se mantiene local; si se personaliza, se documenta el cambio en `DOCUMENTACION-HORILLA.md`
