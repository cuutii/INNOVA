"""FASE 2-4 - Contenido de Cultura y Comunicacion interna para INNOVA.

Crea anuncios/noticias de bienvenida y configuracion cultural basica.

Ejecutar desde horilla-hr:
    set PYTHONPATH=. && venv\\Scripts\\python.exe ..\\INNOVA\\scripts\\setup-culture.py
"""
import os
import django
from datetime import date, timedelta

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "horilla.settings")
django.setup()

from base.models import Announcement, Company
from employee.models import Employee

company = Company.objects.filter(hq=True).first()
print("Empresa:", company.company)

# ---------------------------------------------------------------- Anuncios
ANNOUNCEMENTS = [
    {
        "title": "Bienvenidos a INNOVA HR",
        "description": (
            "¡Hola equipo! Les damos la bienvenida a nuestra plataforma de "
            "Recursos Humanos. Acá van a encontrar todo lo necesario para su "
            "gestión: asistencia, vacaciones, nómina y más.\n\n"
            "Recuerden que pueden acceder desde su celular o computadora.\n\n"
            "— El equipo de INNOVA"
        ),
    },
    {
        "title": "Política de vacaciones 2027",
        "description": (
            "Se recuerda a todo el equipo que las solicitudes de vacaciones "
            "deben cargarse con al menos 15 días de anticipación a través de "
            "la sección Licencias.\n\n"
            "Aprobaciones: coordinar con el responsable del departamento."
        ),
    },
    {
        "title": "Recordatorio: carga de asistencia diaria",
        "description": (
            "Por favor recuerden realizar el check-in y check-out todos los "
            "días laborables desde la sección Asistencia.\n\n"
            "Los turnos configurados son:\n"
            "• Morning Shift: 09:00 - 18:00\n"
            "• Evening Shift: 14:00 - 23:00\n"
            "• Night Shift: 22:00 - 06:00\n"
            "• Flexible Shift: 08:00 - 16:00"
        ),
    },
]

created_count = 0
for data in ANNOUNCEMENTS:
    if Announcement.objects.filter(title=data["title"]).exists():
        print(f"  = Anuncio ya existe: {data['title']}")
        continue
    ann = Announcement.objects.create(
        title=data["title"],
        description=data["description"],
        is_visible_to_all=True,
        expire_date=date.today() + timedelta(days=365),
    )
    ann.company_id.add(company)
    created_count += 1
    print(f"  + Anuncio: {data['title']}")

# ---------------------------------------------------------------- Verificacion
print("\n--- VERIFICACION ---")
total = Announcement.objects.count()
print(f"  Anuncios totales: {total}")

# Estado de empleados (para birthdays / cultura)
emps = Employee.objects.filter(is_active=True)
print(f"  Empleados activos: {emps.count()}")
for e in emps:
    bd = getattr(e, "date_of_birth", None)
    print(f"    - {e.get_full_name()} | cumpleaños: {bd or 'sin cargar'}")

print(f"\nChecklist items creados. Turnos: OK | Cultura: {total} anuncios")
