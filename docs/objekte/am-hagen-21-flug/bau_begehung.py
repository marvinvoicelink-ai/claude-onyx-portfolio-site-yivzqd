"""Neuer Ablauf (Marvin 30.12.): Zeitraffer -> Flug ums Haus -> 3D-Drehen -> Wohnung waehlen und selbst begehen.
Liest die fertige Scroll-Seite, laesst nur die Haus-Kapitel uebrig und haengt 3D-Drehen und Wohnungsauswahl an.
Aufruf: python3 bau_begehung.py <quelle.html> <ziel.html>. Die alte Seite (scroll.html) bleibt unveraendert liegen."""
import json, re, sys
t = open(sys.argv[1], encoding="utf-8").read()
def lies(name):
    m = re.search(r"const %s = (\[.*?\]);\n" % name, t, re.S); assert m, name; return m, json.loads(m.group(1))
def setze(name, wert):
    global t
    m, _ = lies(name); t = t[:m.start(1)] + json.dumps(wert, ensure_ascii=False) + t[m.end(1):]
def ers(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:70]); t = t.replace(a, b)
setze("KAPITEL", [k for k in lies("KAPITEL")[1] if k["g"] == 0])
setze("GRUPPEN", lies("GRUPPEN")[1][:1])
setze("ORBITS", [o for o in lies("ORBITS")[1] if o["id"] in ("orbit-alt", "rund360")])
W = [(5, "Dachgeschoss, zwei Balkone", 238), (4, "Obergeschoss, mit Balkon", 261), (3, "Erdgeschoss Ost, mit Balkon", 129), (2, "Erdgeschoss West, mit Balkon", 160), (1, "1. Untergeschoss, mit Terrasse", 197)]
P = {5: (40.2, 23.4), 4: (40.2, 38.8), 2: (40.2, 54.8), 3: (66.4, 54.8), 1: (40.2, 69.7)}
ers("</style>\n</head>", """
/* Neuer Ablauf 30.12.: 3D-Drehen und Wohnungsauswahl nach dem Flug */
.teil{padding:clamp(48px,9vh,96px) var(--rand);background:var(--hell)}
.teil h2{margin:0 0 6px;font:600 clamp(30px,5vw,48px)/1.08 var(--serif)}
.teil>p{margin:0 0 24px;color:var(--tinte-2);max-width:52ch}
.dreh{position:relative;display:block;width:100%;padding:0;border:0;border-radius:18px;overflow:hidden;cursor:pointer;background:#dfe3da;aspect-ratio:16/9;max-height:76svh}
.dreh img,.hauswahl img{width:100%;height:100%;object-fit:cover;display:block}
.dreh span{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);display:flex;gap:10px;align-items:center;white-space:nowrap;border-radius:999px;padding:14px 22px;background:var(--gruen);color:#fff;font:600 15px/1 var(--sans)}
.dreh svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2.2}
.dreh:focus-visible,.hauswahl a:focus-visible,.liste a:focus-visible,.zur:focus-visible{outline:3px solid var(--gruen);outline-offset:3px}
@media (max-width:700px){.dreh{aspect-ratio:4/5}}
.kiz{position:absolute;left:12px;top:12px;z-index:1;border-radius:999px;padding:7px 11px;background:rgba(255,255,255,.86);color:var(--tinte);font:500 11.5px/1 var(--sans);font-style:normal}
.auswahl{display:grid;gap:18px}
@media (min-width:980px){.auswahl{grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:36px;align-items:center}}
.hauswahl{position:relative;border-radius:18px;overflow:hidden;aspect-ratio:1250/727;background:#dfe3da}
.hauswahl a{position:absolute;transform:translate(-50%,-50%);width:44px;height:44px;display:grid;place-items:center;text-decoration:none}
.hauswahl b{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:var(--gruen);color:#fff;border:2px solid #fff;font:700 15px/1 var(--sans);box-shadow:0 2px 10px rgba(0,0,0,.3)}
.liste{list-style:none;margin:0;padding:0}.liste li+li{border-top:1px solid var(--linie)}
.liste a{display:flex;align-items:center;gap:14px;padding:15px 4px;text-decoration:none}
.liste strong{display:block;font:600 18px/1.2 var(--sans)}.liste small{display:block;margin-top:3px;font-size:14px;color:var(--tinte-2)}
.liste a>span:last-child{margin-left:auto;flex:none;border-radius:999px;padding:10px 15px;background:rgba(74,124,92,.12);color:var(--gruen);font:600 13px/1 var(--sans)}
.liste a:hover>span:last-child{background:var(--gruen);color:#fff}
.innen{position:fixed;inset:0;z-index:30;background:#111}.innen[hidden]{display:none}
.innen iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.zur{position:absolute;z-index:2;left:calc(10px + env(safe-area-inset-left));top:calc(8px + env(safe-area-inset-top));height:44px;min-width:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,255,255,.25);background:rgba(17,17,17,.74);color:#fff;font:600 14px/1 var(--sans);cursor:pointer}
@media (max-width:720px){.zur{padding:0}.zur span{display:none}}
</style>
</head>""")
drei = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16M8 8l-4 4 4 4M16 8l4 4-4 4"/></svg>'
punkte = "".join(f'<a href="#wohnung-{n}" aria-label="Wohnung {n} begehen, {wo}" style="left:{P[n][0]}%;top:{P[n][1]}%"><b>{n}</b></a>' for n, wo, _ in W)
liste = "".join(f'<li><a href="#wohnung-{n}" data-n="{n}"><span><strong>Wohnung {n}</strong><small>{wo} · {q} m²</small></span><span>Reingehen</span></a></li>' for n, wo, q in W)
ers("</main>\n", f"""</main>

<section class="teil" id="drehen">
  <h2>Das Haus von allen Seiten</h2>
  <p>Drehen Sie das fertige Haus selbst, einmal ganz herum.</p>
  <button class="dreh" id="dreh" type="button" aria-label="Haus selbst drehen"><img src="img/r/aussen-west.webp" alt="" loading="lazy"><i class="kiz">KI-Visualisierung</i><span>{drei}Haus drehen</span></button>
</section>

<section class="teil" id="wohnungen">
  <h2>Wohnung wählen und reingehen</h2>
  <p>Tippen Sie auf eine Wohnung und laufen Sie selbst durch alle Räume: Boden antippen zum Gehen, ziehen zum Umsehen.</p>
  <div class="auswahl"><div class="hauswahl"><img src="wohnungen/haus.webp" alt="Das Haus von der Talseite mit den Nummern der Wohnungen" loading="lazy"><i class="kiz">KI-Visualisierung</i>{punkte}</div><ol class="liste">{liste}</ol></div>
</section>
<div class="innen" id="innen" role="dialog" aria-modal="true" aria-label="Wohnung begehen" hidden><button class="zur" id="zur" type="button" aria-label="Zurück zur Auswahl">←<span>&nbsp;Alle Wohnungen</span></button></div>
""")
ers('aria-label="Flug ums Haus und durch alle fünf Wohnungen"', 'aria-label="Zeitraffer und Flug ums Haus"')
ers("Flug ums Haus und durch die Wohnungen", "Flug ums Haus")
ers("ein Flug ums Haus und durch alle fünf Wohnungen.", "einmal ums Haus fliegen und alle fünf Wohnungen selbst begehen.")
# Knopf "3D drehen" in der Leiste und der neue Abschnitt oeffnen dieselbe Drehansicht (immer mit dem fertigen Haus); Leiste bekommt "Wohnungen"
ers("    b.addEventListener(\"click\", oeffne);\n", """    b.addEventListener("click", oeffne);
    $("#dreh").addEventListener("click", () => { oeffne(); waehle(zustand.find((z) => z.o.id === "rund360")); });
    const lw = document.createElement("li"), bw = document.createElement("button");
    bw.type = "button"; bw.textContent = "Wohnungen"; bw.addEventListener("click", () => { halt(); $("#wohnungen").scrollIntoView(); });
    lw.appendChild(bw); wahl.appendChild(lw);
""")
# Gebremstes Scrollen nur im Flug; darunter scrollt die Seite normal
ers("      if (e.ctrlKey) return; // Zoomen nicht anfassen\n", """      if (e.ctrlKey) return; // Zoomen nicht anfassen
      if (rundOffen()) return;
      const rand = bahn.getBoundingClientRect().bottom - innerHeight;
      if (rand < -1 || (rand <= 2 && e.deltaY > 0)) { clearTimeout(ruhe); ist = ziel = scrollY; return; }
""")
ers("  /* Bilder laden */\n", "  const rundOffen = () => $(\"#rund\").classList.contains(\"offen\") || !$(\"#innen\").hidden;\n\n  /* Bilder laden */\n")
ers("})();\n</script>\n</body>", """
  /* Wohnung begehen: eigener Rahmen, wird beim Verlassen entfernt und gibt den Speicher frei */
  const innen = $("#innen"); let rahmen = null, offen = 0;
  function zeigen() {
    const n = +((/^#wohnung-([1-5])$/.exec(location.hash) || [])[1] || 0);
    if (n === offen) return;
    const vorher = offen; offen = n; if (rahmen) { rahmen.remove(); rahmen = null; }
    innen.hidden = !n; document.documentElement.style.overflow = n ? "hidden" : "";
    if (n) { halt(); rahmen = document.createElement("iframe"); rahmen.title = `Wohnung ${n} begehen`; rahmen.src = `wohnungen/w${n}/index.html`; rahmen.addEventListener("load", () => rahmen && rahmen.focus()); innen.appendChild(rahmen); }
    else if (vorher) { $("#wohnungen").scrollIntoView(); document.querySelector(`.liste a[data-n="${vorher}"]`).focus({ preventScroll: true }); }
  }
  const raus = () => { history.replaceState(null, "", location.pathname + location.search); zeigen(); };
  $("#zur").addEventListener("click", raus);
  addEventListener("message", (e) => { if (rahmen && e.source === rahmen.contentWindow && e.data === "zurueck") raus(); });
  addEventListener("keydown", (e) => { if (e.key === "Escape" && offen) raus(); });
  addEventListener("hashchange", zeigen); zeigen();
  if (location.hash === "#wohnungen") $("#wohnungen").scrollIntoView();
})();
</script>
</body>""")
open(sys.argv[2], "w", encoding="utf-8").write(t); print("ok", len(t))
