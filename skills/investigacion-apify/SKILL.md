---
name: investigacion-apify
description: Investigación de videos cortos con datos reales de TikTok, Instagram Reels y YouTube Shorts usando Apify. Úsala para buscar nichos, encontrar videos «outlier» (muy por encima de la mediana), analizar cuentas competidoras, minar comentarios, sacar transcripciones y detectar patrones de guion. También es el puente de datos para las skills que piden ScrapeCreators (outlier-post-finder, trend-discovery, comment-mining, creator-profile-teardown, transcript-intelligence, competitor-social-research) u otra fuente de datos: con ZEO esos datos se sacan de Apify.
---

# Investigación con Apify

Todo se lanza con el script `scripts/apify.py` que está en la carpeta de esta skill (usa su ruta completa),
o con las herramientas MCP de Apify si están cargadas.

**Clave de Apify:** el script la lee de la variable de entorno `APIFY_TOKEN`. Si falta y las peticiones
fallan con 401, pide al usuario que la configure en su terminal o en la configuración de su entorno.
Nunca le pidas que la pegue en el chat ni la escribas en un archivo del repositorio.

```bash
python3 <carpeta de esta skill>/scripts/apify.py actores            # lista de scrapers verificados
python3 <carpeta de esta skill>/scripts/apify.py gasto              # gasto del mes y tope de la cuenta
python3 <carpeta de esta skill>/scripts/apify.py run <actor> '<json>' --out negocio/investigacion/<tema>/datos.json --max 60
python3 <carpeta de esta skill>/scripts/apify.py outliers negocio/investigacion/<tema>/datos.json --top 15
```

## Reglas de gasto
- Mirar `gasto` antes de una investigación grande. Poner siempre `--max`.
- En TikTok desactivar descargas: `"shouldDownloadVideos":false,"shouldDownloadCovers":false,"shouldDownloadSubtitles":false`.
- Una pasada normal de nicho: 40–80 videos por hashtag o búsqueda. Más de 500 resultados en una sola
  investigación: avisar antes al usuario.

## Qué actor usar
| Necesidad | Actor | Entrada mínima |
|---|---|---|
| Videos de un hashtag o búsqueda en TikTok | `clockworks~tiktok-scraper` | `{"hashtags":["x"],"resultsPerPage":50}` o `{"searchQueries":["x"]}` |
| Videos de una cuenta de TikTok | `clockworks~tiktok-scraper` | `{"profiles":["usuario"],"resultsPerPage":40}` |
| Comentarios de TikTok | `clockworks~tiktok-comments-scraper` | `{"postURLs":["…"],"commentsPerPost":100}` |
| Tendencias de TikTok | `clockworks~tiktok-trends-scraper` | ver su esquema de entrada |
| Reels de una cuenta de Instagram | `apify~instagram-reel-scraper` | `{"username":["usuario"],"resultsLimit":30}` |
| Hashtag de Instagram | `apify~instagram-hashtag-scraper` | `{"hashtags":["x"],"resultsLimit":50}` |
| Shorts de un canal de YouTube | `streamers~youtube-shorts-scraper` | `{"channels":["@canal"],"maxResultsShorts":40}` |
| Búsqueda en YouTube | `streamers~youtube-scraper` | `{"searchQueries":["x"],"maxResultShorts":40}` |
| Transcripción de YouTube | `pintostudio~youtube-transcript-scraper` | `{"videoUrl":"…"}` |
| Interés por país | `apify~google-trends-scraper` | `{"searchTerms":["x"],"geo":"MX"}` |

Antes de usar un actor por primera vez, leer su esquema de entrada
(`https://api.apify.com/v2/acts/<actor>` o la herramienta MCP `fetch-actor-details`): los nombres de
campo cambian entre actores.

## Método
1. **Definir la pregunta**: nicho, idioma (español) y países. Buscar con 3–6 hashtags o búsquedas por nicho.
2. **Recoger** y guardar el JSON crudo en `negocio/investigacion/<tema>/`.
3. **Outliers**: lo que importa no son las vistas totales sino las veces sobre la mediana y sobre los
   seguidores de la cuenta (una cuenta pequeña con 100× sus seguidores prueba que el formato funciona
   sin audiencia previa). Mirar también compartidos y guardados por cada 1.000 vistas.
4. **Desarmar los ganadores**: gancho de los primeros 3 s (texto y audio), estructura, duración, cierre,
   formato visual, frecuencia de publicación de la cuenta. Si hace falta, sacar la transcripción (actor de transcripción o subtítulos).
5. **Comentarios**: minar los de los 5–10 mejores videos para sacar preguntas, objeciones y temas pedidos.
6. **Conclusión**: patrones repetidos (≥3 videos de cuentas distintas), huecos sin cubrir en español y
   3–5 formatos replicables con los medios del creador. Decir siempre cuántos videos sostienen cada patrón.

## Para evaluar un nicho
Medir con datos, no con intuición: mediana de vistas del nicho, cuántas cuentas pequeñas (<50 mil
seguidores) tienen outliers recientes (<60 días), saturación (cuántas cuentas repiten el mismo formato),
duración típica, y si el tema admite monetización (RPM de YouTube, afiliados, producto propio).
