---
description: Convierte el informe de investigación de una marca en su documento de arranque, listo para abrir un chat propio para esa marca.
argument-hint: <marca> [ruta del informe]
---

Carga la skill `zeo`. Marca e informe: $ARGUMENTS

1. Localiza la carpeta de la marca en `negocio/marcas/`. Si el informe no está guardado ahí, guárdalo como
   `02_investigacion.md` (o `.pdf`). Si no hay informe, dilo y ofrece lanzar la investigación con el agente
   `investigador`.
2. Lee el informe completo, sobre todo la sección «RESUMEN PARA ZEO», y `negocio/PERFIL.md`.
3. Escribe `03_documento_marca.md` con la plantilla `references/documento_marca.md` de la skill `zeo`. Todo lo que
   afirmes debe salir del informe; marca como «supuesto» lo que sea criterio tuyo. Incluye:
   - Nombre, usuarios a comprobar, promesa y por qué es distinta (con datos).
   - Público, con sus palabras sacadas de los comentarios.
   - Personaje y voz, si los hay, con el prompt base de la imagen de referencia.
   - Pilares con porcentaje y razón medida; formato y estructura de los videos.
   - 30 ideas priorizadas, cada una con el dato que la respalda.
   - Producto, precio y embudo; calendario según las horas del creador; metas a 30, 60 y 90 días.
   - Reglas de la marca y riesgos.
   - Decisiones pendientes que solo el creador puede tomar.
4. Usa el agente `director-de-marca` para revisar la coherencia y el agente `critico` para revisar los ganchos del
   banco de ideas si el tiempo lo permite.
5. Anota en `negocio/DECISIONES.md` las decisiones clave de la marca.
6. Explica cómo abrir el chat de la marca: en Claude Code, una sesión nueva en este proyecto diciendo «Trabajemos
   <marca>, lee su documento»; en claude.ai, un Proyecto con el documento como instrucciones y el informe como
   archivo.
