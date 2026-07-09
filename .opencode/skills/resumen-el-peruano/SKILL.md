---
name: resumen-el-peruano
description: Busca y descarga noticias políticas del diario El Peruano para una fecha específica. El usuario debe indicar la fecha. Usar SOLO cuando el usuario pida explícitamente "resumen-el-peruano" o "el peruano" con una fecha. NO activar para búsquedas generales de noticias peruanas.
---

# Resumen El Peruano

Skill para buscar las noticias políticas más importantes del diario El Peruano para una fecha específica y guardar un resumen en JSON.

## Flujo

1. **Pedir la fecha al usuario** si no la proporcionó. El formato debe ser `YYYY-MM-DD`. Advertir que **solo** se descargarán noticias de ese día exacto.

2. **Buscar en la web** usando `websearch` con query tipo:
   `"El Peruano" política <fecha>` y `site:elperuano.pe <fecha literal>`.

3. **Consultar fuentes complementarias** que replican contenido de El Peruano:
   - `https://elperuano.pe/politica`
   - `https://www.tvperu.gob.pe/noticias/politica/` (buscar normas legales del día)
   - `https://peru21.pe/politica/` (sección "cortitas")
   - `https://rpp.pe/politica/` (noticias del día)

4. **Extraer titulares y resúmenes** de una línea para cada noticia política encontrada.

5. **Guardar** en un archivo JSON con nombre:
   `noticias_politica_elperuano_<fecha>.json`

   Formato:
   ```json
   [
     {
       "titular": "Título de la noticia",
       "resumen": "Resumen de una línea."
     }
   ]
   ```

## Consideraciones

- El sitio de El Peruano carga contenido con JavaScript; si no se obtienen artículos directamente, usar fuentes que replican su contenido (TVPerú, RPP, Peru21).
- Verificar que la fecha del JSON corresponda exactamente al día solicitado.
- El usuario debe confirmar que quiere solo noticias de ese día específico.
