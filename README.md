# ZEO — tu socio de marketing con IA

ZEO es un plugin para **Claude Code** pensado para creadores de contenido en español (TikTok, Reels, Shorts).
Habla contigo como un socio que sabe de estrategia, marca, guiones, métricas y dinero: da su opinión, te lleva la
contraria si ve un fallo y decide con datos.

## Qué trae
- **Skill `zeo`:** la personalidad y las reglas del socio, y la memoria del negocio en la carpeta `negocio/` de
  tu proyecto.
- **6 agentes:** `investigador` (Apify, outliers, patrones), `guionista` (5 ganchos por guion), `critico`
  (PASA / VUELVE), `estratega`, `director-de-marca` y `analista`.
- **4 comandos:**
  - `/zeo:inicio` — configura tu negocio (perfil, cuentas, decisiones).
  - `/zeo:marca <nombre>` — prepara una cuenta nueva y su prompt de investigación.
  - `/zeo:documento <marca>` — convierte la investigación en el documento de arranque de la marca.
  - `/zeo:semana` — revisión semanal: qué repetir, cambiar o dejar.
- **Más de 50 skills** de guiones, ganchos, viralidad, marca personal, estrategia, métricas, ofertas y mentoría,
  más `mentor` (coach) e `investigacion-apify` (con su script).

## Instalar
Repositorio privado: necesitas acceso a `ZenonGroup/zeo` con tu cuenta de GitHub (git debe poder clonarlo en tu equipo).

En Claude Code:

```
/plugin marketplace add zenongroup/zeo
/plugin install zeo@zeo
```

Luego abre tu proyecto de contenido y escribe `/zeo:inicio`.

## Apify (para investigar)
La skill `investigacion-apify` lee tu clave de la variable de entorno `APIFY_TOKEN`. Ponla en tu sistema
(nunca la pegues en el chat ni la subas a un repositorio):

```
export APIFY_TOKEN=tu_clave
```

## Créditos
Las skills de terceros son MIT y se incluyen con su licencia. Origen y commit de cada una en
`LICENCIAS/FUENTES.md`; textos de licencia en `LICENCIAS/`.
