#!/usr/bin/env python3
"""Investigación con Apify.

La clave nunca va en el repo: se lee de la variable de entorno APIFY_TOKEN. Si no existe (por ejemplo,
en un entorno cuyo proxy ya la inyecta), las peticiones salen sin cabecera de autorización.

Uso:
  python3 herramientas/apify.py actores
  python3 herramientas/apify.py run <actor> '<json de entrada>' --out datos.json [--max 50]
  python3 herramientas/apify.py outliers datos.json [--top 15]
  python3 herramientas/apify.py gasto

`run` lanza el actor, espera a que termine y guarda los resultados en JSON.
`outliers` ordena los videos por «veces sobre la mediana» de vistas (y por cuenta si hay datos).
"""
import argparse
import json
import os
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.apify.com/v2"

ACTORES = {
    "clockworks~tiktok-scraper": "TikTok: hashtags, búsquedas, perfiles o URLs de video",
    "clockworks~tiktok-profile-scraper": "TikTok: videos de un perfil",
    "clockworks~tiktok-comments-scraper": "TikTok: comentarios de un video",
    "clockworks~tiktok-trends-scraper": "TikTok: tendencias (hashtags, sonidos, creadores)",
    "apify~instagram-reel-scraper": "Instagram: reels de un perfil",
    "apify~instagram-hashtag-scraper": "Instagram: publicaciones por hashtag",
    "apify~instagram-profile-scraper": "Instagram: datos de un perfil",
    "apify~instagram-comment-scraper": "Instagram: comentarios de una publicación",
    "streamers~youtube-shorts-scraper": "YouTube Shorts de un canal",
    "streamers~youtube-scraper": "YouTube: búsqueda, canales y videos",
    "streamers~youtube-comments-scraper": "YouTube: comentarios",
    "pintostudio~youtube-transcript-scraper": "YouTube: transcripción de un video",
    "apify~google-trends-scraper": "Google Trends: interés por término y país",
}


def llamar(metodo, ruta, cuerpo=None, params=None):
    url = f"{API}{ruta}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
    cabeceras = {"Content-Type": "application/json"}
    token = os.environ.get("APIFY_TOKEN")
    if token:
        cabeceras["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=datos, method=metodo, headers=cabeceras)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"Apify respondió {e.code}: {e.read().decode()[:400]}")


def run(actor, entrada, salida, maximo, espera):
    actor = actor.replace("/", "~")
    params = {"maxItems": maximo} if maximo else None
    r = llamar("POST", f"/acts/{actor}/runs", entrada, params)["data"]
    rid, ds = r["id"], r["defaultDatasetId"]
    print(f"run {rid} iniciado ({actor})", file=sys.stderr)
    t0 = time.time()
    while True:
        r = llamar("GET", f"/actor-runs/{rid}", params={"waitForFinish": 30})["data"]
        if r["status"] not in ("READY", "RUNNING"):
            break
        if time.time() - t0 > espera:
            llamar("POST", f"/actor-runs/{rid}/abort")
            print("tiempo agotado: run abortado, se guardan los resultados parciales", file=sys.stderr)
            break
    params = {"clean": "true", "format": "json"}
    if maximo:
        params["limit"] = maximo
    items = llamar("GET", f"/datasets/{ds}/items", params=params)
    with open(salida, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)
    costo = r.get("usageTotalUsd")
    print(f"{r['status']}: {len(items)} resultados → {salida} (costo ≈ ${costo})")


def _num(d, *claves):
    for c in claves:
        v = d
        for parte in c.split("."):
            v = v.get(parte) if isinstance(v, dict) else None
        if isinstance(v, (int, float)):
            return v
    return None


def outliers(archivo, top):
    items = json.load(open(archivo, encoding="utf-8"))
    filas = []
    for it in items:
        vistas = _num(it, "playCount", "videoPlayCount", "videoViewCount", "viewCount", "views")
        if not vistas:
            continue
        autor = (it.get("authorMeta") or {}).get("name") or it.get("ownerUsername") or it.get("channelName") or "?"
        texto = (it.get("text") or it.get("caption") or it.get("title") or "").replace("\n", " ")
        filas.append({
            "vistas": vistas, "autor": autor, "texto": texto[:90],
            "likes": _num(it, "diggCount", "likesCount", "likes") or 0,
            "compartidos": _num(it, "shareCount") or 0,
            "guardados": _num(it, "collectCount") or 0,
            "comentarios": _num(it, "commentCount", "commentsCount") or 0,
            "seguidores": _num(it, "authorMeta.fans", "numberOfSubscribers") or 0,
            "dur": _num(it, "videoMeta.duration", "videoDuration") or 0,
            "url": it.get("webVideoUrl") or it.get("url") or "",
        })
    if not filas:
        sys.exit("No encontré videos con vistas en ese archivo.")
    mediana = statistics.median(f["vistas"] for f in filas)
    for f in filas:
        f["x"] = f["vistas"] / mediana if mediana else 0
        f["x_seg"] = f["vistas"] / f["seguidores"] if f["seguidores"] else 0
    filas.sort(key=lambda f: f["x"], reverse=True)
    print(f"{len(filas)} videos · mediana de vistas: {int(mediana):,}")
    for f in filas[:top]:
        print(f"{f['x']:6.1f}x mediana | {f['vistas']:>11,} vistas | {f['x_seg']:6.1f}x seguidores | "
              f"comp {f['compartidos']:,} guard {f['guardados']:,} | {int(f['dur'])}s | @{f['autor']} | {f['texto']}\n        {f['url']}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("actores")
    sub.add_parser("gasto")
    r = sub.add_parser("run")
    r.add_argument("actor")
    r.add_argument("entrada", help="JSON de entrada del actor (o @archivo.json)")
    r.add_argument("--out", required=True)
    r.add_argument("--max", type=int, default=0, help="tope de resultados (controla el gasto)")
    r.add_argument("--espera", type=int, default=600, help="segundos máximos de espera")
    o = sub.add_parser("outliers")
    o.add_argument("archivo")
    o.add_argument("--top", type=int, default=15)
    a = p.parse_args()
    if a.cmd == "actores":
        for k, v in ACTORES.items():
            print(f"{k:42} {v}")
    elif a.cmd == "gasto":
        uso = llamar("GET", "/users/me/usage/monthly")["data"]
        lim = llamar("GET", "/users/me/limits")["data"]["limits"]
        print(f"Gastado este mes: ${uso.get('totalUsageCreditsUsdAfterVolumeDiscount', 0):.2f} "
              f"de ${lim.get('maxMonthlyUsageUsd')}")
    elif a.cmd == "run":
        txt = open(a.entrada[1:], encoding="utf-8").read() if a.entrada.startswith("@") else a.entrada
        run(a.actor, json.loads(txt), a.out, a.max, a.espera)
    else:
        outliers(a.archivo, a.top)


if __name__ == "__main__":
    main()
