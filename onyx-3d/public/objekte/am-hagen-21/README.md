# Am Hagen 21, Gevelsberg (Grünovia GmbH) – Objekt-Website

Stand: Vorschau für den Kunden, noch nicht von ihm freigegeben, `noindex`.

- Öffentliche Vorschau: https://am-hagen-21.vercel.app (eigenes Vercel-Projekt `am-hagen-21`, Root = dieser Ordner, kein Build, ohne Login). Wichtig: Neue Pushes landen nur als Vorschau-Deployment; danach den Alias `am-hagen-21.vercel.app` per Vercel `assign_alias` auf das neueste Deployment setzen.
- `f/a1`–`f/a3`, `f/r2`, `f/e1`–`f/e4`: Scroll-Flug (KI-Visualisierung auf Basis echter Drohnenfotos): Tal, Anflug, Talseite, über das Dach, Straßenseite, Haustür Wohnung 2, Flur, Wohnraum. Je `d/` (1440×810) und `m/` (720×1280).
- `img/r/`: Außen- und Raumbilder (KI-Visualisierung), `lage-tal` und `heute-vorne` sind Originalfotos.
- `img/plan/`: Grundrisse der Architektin, grau.
- Formular: Netlify Forms, funktioniert nur auf onyx-ai.de; auf anderen Hosts Vorschau-Hinweis.
- `vercel.json`: Schrägstrich am Ende, noindex-Header, Cache.
- `video/w1`–`w5.mp4`: Rundgang je Wohnung (Flur bis Glasfront/Balkon), 1280×720, ohne Ton.

## Prüfroutine (gilt für jedes Objekt, aus Am Hagen 21 gelernt)

Vor dem Einbauen jedes Bilds/Clips:
1. **Gegen die Ansichten prüfen, nicht nur gegen Grundrisse:** Ansicht Nord/Ost/Süd/West aus dem Entwurf daneben legen. Wo endet der Bau, welche Seite hat Balkone, wo sind Türen, Fensterachsen, Dachkante (Flachdach ohne Geländer, wo der Plan keins zeigt).
2. **Gegen das echte Foto vom Bestand prüfen:** Gleicher Standpunkt → Hauskanten müssen an derselben Stelle stehen (Fehler 01.12.: Bau ragte eine Fensterachse über den Vorbau hinaus, Balkone auf der Straßenseite).
3. **Himmelsrichtung jeder Fassade im Bild benennen**, bevor man urteilt (eigene Verwechslung 01.12.: Nordfassade für Ostfassade gehalten).
4. **Ausblick nur nach echten Fotos aus dem Fenster**, Augenhöhe je Geschoss (hier W1 ≈ 4 m, EG ≈ 7,5 m, OG ≈ 10,5 m, DG ≈ 13,5 m).
5. **Erst Standbilder festzurren, dann Videos rendern.** Clips von alten Keyframes sind wertlos (01.12. ca. 180 Credits verloren).
6. Clips per Kontaktbogen auf Sprünge/Morphing prüfen; 4-s-Clips scheitern bei minimax_h3, 6–7 s nehmen.
7. **Nach dem Deploy live prüfen:** Alias `am-hagen-21.vercel.app` per `assign_alias` aufs neueste Deployment, dann Dateihash live vs. lokal vergleichen. Erst danach „online“ melden.
8. Alles, was an den Kunden geht, als KI-Visualisierung kennzeichnen; Kunde gibt jedes Bild frei.
