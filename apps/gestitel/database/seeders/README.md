# Seeders — `GESTITEL/database/seeders/`

- El esquema base y datos semilla completos para PostgreSQL 16 (usados por Docker Compose en `/docker-entrypoint-initdb.d:ro`) residen en `../migrations/01_init_gestitel_db.sql`.
- Los seeds UNSA específicos pueden regenerarse en esta carpeta ejecutando `python scripts/generate_unsa_seeds.py` (genera `02_unsa_seeds.sql`).
- Los archivos SQL históricos originales previos a la consolidación se encuentran en `../archive/`.
