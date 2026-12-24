"""Aplica la identidad INNOVA de forma segura.

NOTE: ejecutar desde la carpeta horilla-hr:
    cd horilla-hr
    ..\\INNOVA\\scripts\\apply-brand-innova.py  ->  python ..\\INNOVA\\scripts\\apply-brand-innova.py
"""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "horilla.settings")
django.setup()

from base.models import Company
from horilla_theme.models import HorillaColorTheme, CompanyTheme

# 1) Diagnosticar empresas existentes
companies = list(Company.objects.all())
print("Empresas encontradas:", [(c.id, c.company, c.hq) for c in companies])

old = Company.objects.filter(company="Cuti Tech").first()
dupes = Company.objects.filter(company="INNOVA")

if old:
    # Renombrar la empresa original (conserva empleados/dep./puestos)
    old.company = "INNOVA"
    old.hq = True
    old.save()
    company = old
    # Eliminar duplicadas vacías creadas por el intento anterior
    from employee.models import EmployeeWorkInformation
    for d in dupes.exclude(id=old.id):
        if not EmployeeWorkInformation.objects.filter(company_id=d).exists():
            d.delete()
            print("Duplicada eliminada:", d.id)
else:
    company = dupes.first() or Company.objects.create(company="INNOVA", hq=True)

print("Empresa final:", company.id, company.company)

# 2) Logo (buscar en horilla-hr/ o junto al script en INNOVA/assets/)
_candidates = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "innova-logo.png"),
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "innova-logo.png"),
    r"C:\Users\mpsan\OneDrive\Documentos\Proyecto predeterminado\horilla-hr\innova-logo.png",
]
logo_path = next((p for p in _candidates if os.path.exists(p)), None)
if logo_path and not company.icon:
    with open(logo_path, "rb") as f:
        company.icon.save("innova-logo.png", f, save=True)
print("Logo:", company.icon.name or "(vacío)")

# 3) Tema INNOVA
THEME = {
    "name": "INNOVA Navy Teal",
    "description": "Marca INNOVA: azul corporativo con acentos turquesa",
    "primary_50": "#f1f7ff", "primary_100": "#e0efff", "primary_200": "#b8dbff",
    "primary_300": "#85c2ff", "primary_400": "#4da3ff", "primary_500": "#1e88f0",
    "primary_600": "#0b6fd4", "primary_700": "#0a5ab0", "primary_800": "#0d4a8c",
    "primary_900": "#0f3f73",
    "dark_50": "#E6E6E6", "dark_100": "#A8A8A8", "dark_200": "#515151",
    "dark_300": "#1e293b", "dark_400": "#0f2a4a", "dark_500": "#64748B",
    "dark_600": "#0a1626",
    "secondary_50": "#effcf9", "secondary_100": "#d7f7f0", "secondary_200": "#b1efe4",
    "secondary_300": "#7de2d4", "secondary_400": "#43cfbe", "secondary_500": "#1bb5a4",
    "secondary_600": "#0f9c8e", "secondary_700": "#0d7d73", "secondary_800": "#0f635c",
    "secondary_900": "#10514d",
    "is_default": True,
}
theme, _ = HorillaColorTheme.objects.update_or_create(name=THEME["name"], defaults=THEME)
CompanyTheme.objects.update_or_create(company=company, defaults={"theme": theme})

# 4) Estado final
print("--- ESTADO FINAL ---")
print("Empresas:", list(Company.objects.values_list("id", "company", "hq")))
print("Tema default:", HorillaColorTheme.objects.filter(is_default=True).values_list("name", flat=True))
print("Logo:", company.icon.name)
print("CompanyTheme:", CompanyTheme.objects.values_list("company__company", "theme__name"))
