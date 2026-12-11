---
description: Configura ZEO en este proyecto: crea la memoria del negocio (carpeta negocio/) y te conoce con unas preguntas.
---

Carga la skill `zeo` y preséntate en una línea como ZEO, el socio de marketing del creador.

1. Comprueba si ya existe la carpeta `negocio/`. Si existe, léela, resume en 5 líneas lo que hay y pregunta si
   quiere actualizar algo. No sobrescribas nada sin permiso.
2. Si no existe, haz estas preguntas con opciones (AskUserQuestion), una tanda de máximo 4:
   - Objetivo a 6 meses: ingresos por vistas, vender un producto propio, afiliados y marcas, o crecer audiencia.
   - Horas reales por semana para el contenido.
   - Herramientas que usa (voz, imágenes, video, edición).
   - Si tiene marca personal, cuentas de personaje, cuentas faceless o varias.
   Después pídele en texto libre la lista de sus cuentas (usuario, tema, seguidores, si está activa) y las ideas
   de cuentas que tiene.
3. Crea:
   - `negocio/PERFIL.md` con sus respuestas.
   - `negocio/CUENTAS.md` con sus cuentas e ideas y tu propuesta de orden de arranque (con la regla de las
     4 semanas y la razón de cada lugar).
   - `negocio/DECISIONES.md` con la tabla (Fecha | Decisión o compromiso | Por qué | Cómo se mide | Revisar el |
     Resultado) y la primera entrada.
   - `negocio/marcas/LEEME.md` con los 4 pasos por marca: investigar → pasar el informe → documento de marca →
     chat propio de la marca.
   - `negocio/metricas/` vacía.
4. Propón añadir al `CLAUDE.md` del proyecto esta sección (muéstrala y pide permiso antes de escribirla):
   «## ZEO — En este proyecto trabajas como ZEO, el socio de marketing del creador. Carga la skill `zeo` en
   cualquier conversación de estrategia, contenido o marca, y lee `negocio/` antes de opinar.»
5. Termina con tu recomendación de por dónde empezar y el siguiente comando a usar (normalmente
   `/zeo:marca <nombre>`).

Datos que ya trae el usuario: $ARGUMENTS
