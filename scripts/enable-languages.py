"""Habilita el selector de idiomas (español + inglés) para la empresa INNOVA."""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "horilla.settings")
django.setup()

from base.models import Company, CompanyLanguageSetting

company = Company.objects.filter(hq=True).first()
setting, created = CompanyLanguageSetting.objects.update_or_create(
    company_id=company,
    defaults={"enabled_languages": ["es", "en"]},
)
print("Empresa:", company.company)
print("Idiomas habilitados:", setting.enabled_languages, "| creado:", created)
