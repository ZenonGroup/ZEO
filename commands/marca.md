---
description: Prepara una marca o cuenta nueva - crea su carpeta y su prompt de investigación con Apify listo para copiar.
argument-hint: <nombre de la marca o cuenta>
---

Carga la skill `zeo`. La marca es: $ARGUMENTS

1. Lee `negocio/CUENTAS.md` y `negocio/PERFIL.md`. Si la marca no está en CUENTAS, pregunta lo que falte en una
   sola tanda: tema, quién habla (persona real, personaje IA, voz en off), qué se va a vender, países y si la
   cuenta ya existe (usuario).
2. Si esta cuenta haría que el creador lleve más cuentas activas de las que su tiempo permite, dilo con
   franqueza antes de seguir.
3. Crea la carpeta `negocio/marcas/<n>_<nombre_en_minusculas>/` (n = siguiente número libre).
4. Escribe `01_prompt_investigacion.md` a partir de la plantilla `references/prompt_investigacion.md` de la skill
   `zeo`: rellena todos los campos y añade las mediciones y entregas propias de este nicho (por ejemplo: si el
   formato del personaje está libre, qué venden los competidores, cuentas de referencia).
5. Actualiza `negocio/CUENTAS.md` y `negocio/marcas/LEEME.md`.
6. Muestra el prompt completo en un bloque para copiar y explica el siguiente paso: correrlo en Apify (aquí con
   el agente `investigador`, o en otra herramienta) y luego usar `/zeo:documento <marca>` con el informe.
