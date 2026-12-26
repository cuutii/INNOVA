"""Verifica el estado completo del proyecto INNOVA."""
import os
import sys
import django

# Fix encoding for Windows console
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "horilla.settings")
django.setup()

from base.models import (
    Announcement,
    Company,
    DynamicEmailConfiguration,
    EmployeeShift,
    EmployeeShiftSchedule,
    WorkType,
)
from employee.models import Employee

print("=" * 50)
print("ESTADO DEL PROYECTO INNOVA")
print("=" * 50)

company = Company.objects.filter(hq=True).first()
print(f"Empresa: {company.company if company else 'NINGUNA'}")
print(f"Empleados activos: {Employee.objects.filter(is_active=True).count()}")
print(f"Shifts: {EmployeeShift.objects.count()}")
print(f"Horarios (schedules): {EmployeeShiftSchedule.objects.count()}")
print(f"WorkTypes: {WorkType.objects.count()}")
print(f"Anuncios: {Announcement.objects.count()}")
mail = DynamicEmailConfiguration.objects.filter(is_primary=True).first()
print(f"MailServer: {'OK (' + mail.host + ')' if mail and mail.host else 'FALTA'}")

# Idiomas
try:
    from base.models import CompanyLanguageSetting
    langs = CompanyLanguageSetting.objects.filter(company_id=company)
    print(f"Idiomas: {[l.enabled_languages for l in langs] or 'NO CONFIGURADO'}")
except Exception as e:
    print(f"Idiomas: error - {e}")

# Tema
try:
    from horilla_theme.models import CompanyTheme
    theme = CompanyTheme.objects.filter(company_id=company).first()
    print(f"Tema: {theme if theme else 'default'}")
except Exception as e:
    print(f"Tema: {e}")

print("\n--- FASES ---")
fases = {
    "Fase 1 - Base (Shift/WorkType/Mail)": bool(
        EmployeeShift.objects.exists()
        and WorkType.objects.exists()
        and mail and mail.host
    ),
    "Fase 2 - UX/Marca": True,  # ya aplicada
    "Fase 3 - Cultura": Announcement.objects.exists(),
    "Fase 4 - Comunicacion": Announcement.objects.exists(),
    "Fase 5 - IA": False,  # pendiente
}
for k, v in fases.items():
    print(f"  [{'OK' if v else 'FALTA'}] {k}")

print("\n--- PENDIENTES ---")
if not fases["Fase 5 - IA"]:
    print("  [FALTA] Asistente IA (Fase 5)")
print("  [WARN] Cambiar contrasena de admin")
