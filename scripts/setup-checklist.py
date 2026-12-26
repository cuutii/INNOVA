"""FASE 1 - Completa el checklist de setup de INNOVA.

Crea: Turnos (Shift) + Horarios por dia (Shift Schedule) + Tipos de
contrato (Work Type) + Servidor de correo (Mail Server).

Ejecutar desde horilla-hr:
    set PYTHONPATH=. && venv\\Scripts\\python.exe ..\\INNOVA\\scripts\\setup-checklist.py
"""
import os
import django
from datetime import time

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "horilla.settings")
django.setup()

from base.models import (
    Company,
    DynamicEmailConfiguration,
    EmployeeShift,
    EmployeeShiftDay,
    EmployeeShiftSchedule,
    WorkType,
)

company = Company.objects.filter(hq=True).first()
print("Empresa:", company.company, f"(id={company.pk})")

# ---------------------------------------------------------------- Work Types
WORK_TYPES = ["Full Time", "Part Time", "Contract", "Internship"]
for wt in WORK_TYPES:
    obj, created = WorkType.objects.get_or_create(work_type=wt)
    obj.company_id.add(company)
    print(("  + " if created else "  = ") + f"WorkType: {wt}")

# ---------------------------------------------------------------- Shift Days
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday",
        "saturday", "sunday"]
day_objs = {}
for d in DAYS:
    obj, _ = EmployeeShiftDay.objects.get_or_create(day=d)
    obj.company_id.add(company)
    day_objs[d] = obj
print(f"  + {len(day_objs)} EmployeeShiftDay creados")

# ---------------------------------------------------------------- Shifts
# (nombre, hora inicio, hora fin, dias laborables, es noche)
SHIFTS = [
    ("Morning Shift",  time(9,  0), time(18, 0),
     DAYS[:5], False),   # L-V 09:00-18:00
    ("Evening Shift",  time(14, 0), time(23, 0),
     DAYS[:5], False),   # L-V 14:00-23:00
    ("Night Shift",    time(22, 0), time(6,  0),
     DAYS[:5], True),    # L-V 22:00-06:00
    ("Flexible Shift", time(8,  0), time(16, 0),
     DAYS[:5], False),   # L-V 08:00-16:00
]

for name, start, end, work_days, night in SHIFTS:
    shift, created = EmployeeShift.objects.get_or_create(
        employee_shift=name,
        defaults={
            "weekly_full_time": "40:00",
            "full_time": "200:00",
        },
    )
    shift.company_id.add(company)
    print(("  + " if created else "  = ") + f"Shift: {name}")

    for d in work_days:
        sched, s_created = EmployeeShiftSchedule.objects.get_or_create(
            shift_id=shift,
            day=day_objs[d],
            defaults={
                "start_time": start,
                "end_time": end,
                "minimum_working_hour": "08:00",
                "is_night_shift": night,
            },
        )
        sched.company_id.add(company)
        if s_created:
            print(f"      + {d}: {start:%H:%M}-{end:%H:%M}"
                  + ("  (nocturno)" if night else ""))

# ---------------------------------------------------------------- Mail Server
# Se crea la configuracion base (paso del checklist). Las credenciales
# reales se cargan desde Settings -> Mail Server.
mail, m_created = DynamicEmailConfiguration.objects.get_or_create(
    is_primary=True,
    defaults={
        "host": "smtp.gmail.com",
        "port": 587,
        "use_tls": True,
        "use_ssl": False,
        "timeout": 30,
        "from_email": "noreply@innova.com",
        "display_name": "INNOVA",
        "company_id": company,
    },
)
if not m_created and not mail.host:
    mail.host = "smtp.gmail.com"
    mail.port = 587
    mail.save()
print(("  + " if m_created else "  = ") +
      f"Mail Server: {mail.host}:{mail.port} (primary={mail.is_primary})")

# ---------------------------------------------------------------- Verificacion
print("\n--- VERIFICACION ---")
checks = {
    "WorkType": WorkType.objects.filter(company_id=company).exists(),
    "EmployeeShift": EmployeeShift.objects.filter(company_id=company).exists(),
    "EmployeeShiftSchedule":
        EmployeeShiftSchedule.objects.filter(company_id=company).exists(),
    "DynamicEmailConfiguration":
        DynamicEmailConfiguration.objects.filter(
            is_primary=True, host__isnull=False).exists(),
}
for k, v in checks.items():
    print(f"  {'OK ' if v else 'FALTA'} {k}")
print(f"\nTurnos totales: {EmployeeShift.objects.count()} | "
      f"Horarios: {EmployeeShiftSchedule.objects.count()} | "
      f"WorkTypes: {WorkType.objects.count()}")
