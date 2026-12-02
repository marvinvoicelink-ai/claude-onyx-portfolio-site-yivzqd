# Am Hagen 21, Gevelsberg (Grünovia GmbH) – Objekt-Website

Stand: Vorschau für den Kunden, noch nicht von ihm freigegeben, `noindex`.

- Öffentliche Vorschau: https://am-hagen-21.vercel.app (eigenes Vercel-Projekt `am-hagen-21`, Root = dieser Ordner, kein Build, ohne Login). Wichtig: Neue Pushes landen nur als Vorschau-Deployment; danach den Alias `am-hagen-21.vercel.app` per Vercel `assign_alias` auf das neueste Deployment setzen.
- `f/a1`–`f/a3`, `f/r2`, `f/e1`–`f/e4`: Scroll-Flug (KI-Visualisierung auf Basis echter Drohnenfotos): Tal, Anflug, Talseite, über das Dach, Straßenseite, Haustür Wohnung 2, Flur, Wohnraum. Je `d/` (1440×810) und `m/` (720×1280).
- `img/r/`: Außen- und Raumbilder (KI-Visualisierung), `lage-tal` und `heute-vorne` sind Originalfotos.
- `img/plan/`: Grundrisse der Architektin, grau.
- `vercel.json`: Schrägstrich am Ende, noindex-Header, Cache.
- `video/w1`–`w5.mp4`: Rundgang je Wohnung (Flur bis Glasfront/Balkon), 1280×720, ohne Ton.

## Vorgaben von Marvin/Ali (verbindlich)

- **Zielbild (Marvin 01.12., 21 Uhr, mit Referenz-Reel von „der_ki_architekt“):** Wie im Reel: Die KI bekommt die 2D-Pläne (Grundrisse, Schnitt, Ansichten, Lageplan) und erstellt daraus Renderings des fertigen Hauses **für alle vier Ansichten (Nord, Ost, Süd, West), jede direkt aus der jeweiligen Ansichtszeichnung der Architektin**. Das ist die Grundlage. Unser Zusatz: Drohnenflug ums Haus, und **nach dem Drohnenflug geht es direkt ins Haus** – man scrollt wie mit einer Drohne durch jede der 5 Wohnungen (3D-Scroll-Through-Seite).
- **Zweites Vorbild (Marvin 02.12.): unsere eigene Finca-Anzeigen-Vorschau** – nur für Ablauf und Machart: Drohne über Landschaft aufs Haus → ums Haus → fließend hinein in die Räume → Außenbereiche/Aussicht → ruhiges Schlussbild; weiche Blenden, warmes Licht, dezenter KI-Hinweis oben rechts. Kein Bildmaterial von De Haas verwenden, keine Texteinblendungen.
- Alle 5 Wohnungen eingerichtet zeigen.
- Stil-/Materialvorlage fürs Haus: das Rendering aus den Kundenunterlagen (weißer Putz, anthrazit Rahmen, Glasgeländer, Flachdach).
- Arbeitsweise daraus: Jede Außenansicht entsteht mit der passenden Ansichtszeichnung als Bildreferenz (nicht frei beschrieben). Erst wenn die vier Ansichten sitzen und zueinander passen, folgen Schrägansichten/Flug-Keyframes aus diesen vier Bildern.

- **Letzter Stand (Marvin 01.12., 20 Uhr): Es geht rein um das Objekt. Kein Text auf der Seite – keine Beschreibungen, Faktenlisten, Raumlisten, Info-Abschnitte. Die Seite IST die Scroll-Through-Seite: außen ums Haus, durch die Haustür, durch jede Wohnung und jeden wichtigen Raum.** Bleiben dürfen nur: kurze Orientierung im Flug (Wohnung/Raum-Name) und der kleine Hinweis „KI-Visualisierung“ (feste Regel). Alles andere fliegt beim Bau der finalen Scroll-Seite raus.

- Reine Objektseite als Alis Verkaufsunterlage: Ali hat seine Interessenten selbst und zeigt ihnen die Seite. **Kein Formular, kein Kontaktblock, keine Anfrage-Knöpfe** (entfernt 01.12.). Von Ali werden dafür keine Kontaktdaten gebraucht.
- **Inhalt der Seite (Marvin 01.12. abends): nur das fertige Objekt und die Drohnenflüge – außen ums Haus und innen durch die Wohnungen.** Keine Info-Blöcke wie „Lage“ mit Faktenkarten (entfernt). Text nur so viel, wie zum Verstehen nötig.
- Domain egal (Vercel-Vorschau reicht).
- Jede Wohnung exakt nach Plan, alle Räume schön und warm eingerichtet (man muss nicht jede Ecke zeigen, aber alles Wichtige). Wichtigstes: große bodentiefe Glasfront mit komplettem Talblick.
- **Flachdach über dem Penthouse mit Solaranlage** – in jeder Ansicht, in der das Dach sichtbar ist.
- Eingänge laut Plan: **Wohnung 2 an der Nordseite (Straße), ca. ⅓ von der Ostecke, ebenerdig in kleiner Nische (Windfang)**; Haupteingang Treppenhaus (W3–W5) an der Ostseite oben an der Rampe.
- Nordfassade ist ca. doppelt so lang wie die Ostfassade (kein Würfel!). DG im Osten bündig, sonst zur Straße zurückgesetzt mit Geländer; Balkone nur West/Süd.

## Stand 02.12.2026 vormittags

- **Vier Ansichten fertig, direkt aus den Ansichtszeichnungen gerendert:** `img/r/ansicht-nord|ost|sued|west.webp` (Higgsfield-Jobs Nord e2118991-872b-4889-87f5-a743c42dda0f, Ost 288ed34b-06cd-454f-8e32-e2f33410aef9, Süd 4748dbd8-c008-4c9b-9581-65ab3566953f, West 4d18c13c-d8f7-4755-881f-557480f5df8b). Diese vier sind ab jetzt die verbindliche Referenz für jedes Außenbild und jeden Flug-Keyframe (als image_references mitgeben). Alte Außenbilder (aussen-vorne, aussen-garten, aussen-aussicht, dach-pv) und alte Flug-Kapitel werden daraus neu gebaut.
- **Drohnen-/Außen-Keyframes aus den vier Ansichten + echten Standortfotos (02.12.):** `aussen-garten` = Talseite/Süd auf echtem Drohnenfoto (Job 69883fb3-e317-473a-8cdd-7c64190a1e2d), `aussen-vorne` = Nordost auf echtem Bestandsfoto (b43addf2-e423-4a51-9af7-7a895fd0f21a), `aussen-strasse` = Nordwest von der Straße mit Westbalkonen und Tal (a8da4b56-508a-4550-bec6-635b80ea82c3), `aussen-eingang-w2` = Haustür Wohnung 2 nah (44341c82-3179-4e58-9a18-92cae535ff38), `aussen-luft-pruefen` = Luftbild mit PV (57f5c3a0-108c-4cfa-8d95-7df7e6a0aeb2; Ausrichtung der Balkone noch gegen Lageplan prüfen, nicht verwenden bevor geprüft). Echte Standortfotos bei Higgsfield: Süd f3c56408-d0be-4839-b143-6fa35c3f24a2, oben c71e4997-7349-447f-9469-27d4fdf6af2b, Ost b4f3bf9a-b4ae-404c-a666-b19d078b46b5, Nord 0563ba36-0240-48d8-99e9-57c24a70f6b9.
- Luftbild `aussen-luft-pruefen` gegen Lageplan geprüft und in Ordnung (Straße links = Nord, Schotterweg rechts = Süd, Balkone West/Süd, PV auf dem Dach) → verwendbar.
- **Raumbilder korrigiert 02.12. (erledigt aus Arbeitsliste Punkt 4–7):** w5-essen (Dachterrasse mit Glasgeländer davor, Job 9294fe92-99ca-4e92-8268-60cce429b327), w1-glas (überdachte Terrasse, erhöht, b6d01250-9875-4e3f-9502-f285c6382cf9), w1-kochen (Absturzsicherung, erhöht, 477e6668-329f-4448-b844-04400d840649), w3-balkon (offen, d1c1a254-8a11-4662-b44e-660d721c4248), w3-arbeiten (3-m-Schiebetür + Wand, Balkon offen, 3ab75baf-7492-4c29-baba-8d31c079785e), w4-balkon (überdacht, gerades Geländer, a7964b4c-abd0-4e1c-9673-d18e70293dc2). Noch offen: w5-kueche, w5-elternbad, w2-elternbad (Dubletten) und die leichten Punkte (8), Texte (9). Rundgang-Videos w1/w3/w4 passen nicht mehr zu den neuen Standbildern → beim Bau der Scroll-Seite neu.
- **Raumbilder 02.12. zweite Runde (alle Prüfbericht-Punkte erledigt):** neu statt Dublette: w5-kueche (Blick vom Essplatz, Nordfenster BRH 80, Tür West zur Dachterrasse, Job d736144f-bbc5-4562-aba1-f1980d4d71e0), w5-elternbad (kompakt, Ostfenster, 32acc038-2653-458b-9704-e081c2d6b496), w2-elternbad (kompakt, Nordfenster, Tür Ost zum Schlafen, 9301deb9-7f45-4a53-b451-3be160e3a71b). Nachgebessert: w1-schlafen (Fenster BRH 1,00, e660226e-6ae5-4a34-9ba1-163f5b39689b), w1-elternbad (ein Waschtisch, 33e43d32-bbac-4725-bded-6bcd74d0db94), w1-kind1 (Glasbrüstung, tiefer Blick, 3bbabfe7-3c2d-482f-a456-ffacc2d76eed), w1-kind2 (zwei Nordfenster, a7d182d3-5fce-4fa2-a4b5-18fd8c462079), w1-flur (lokal gespiegelt, G.WC links), w3-bad (Balkon vor dem Fenster, b5a35b2b-1ec2-4585-97cf-5cb66c93ea5b), w5-bad (Balkon 2 vor dem Fenster, c485654d-052b-4d4b-9f59-2851bffe18e6). Damit sind alle Standbilder plan-geprüft; als Nächstes Keyframes/Flüge für die reine Scroll-Through-Seite.
- **Scroll-Through-Seite neu (02.12. mittags): nur noch der durchgehende Flug, keine Textblöcke.** `index.html` wird erzeugt, nicht von Hand bearbeiten: Vorlage, Bauskript und Job-Liste liegen in `docs/objekte/am-hagen-21-flug/` (`bau.py` baut aus `clips/<id>.mp4` die Bildfolgen `f/<id>/d` 1280×720 und `m` 608×1080 mit 7 Bildern/s und setzt die Kapitelliste in `index.vorlage.html` ein; Pfade im Skript ggf. anpassen). 50 Kapitel: 20 KI-Flugclips (minimax_h3, 6 s, 2K, start_image/end_image zwischen den plangeprüften Standbildern, je 12 Credits; IDs in `jobs.txt`) und 30 Standbild-Kapitel (Bild aus `img/r/`, langsame Zufahrt wird im Browser berechnet, keine Bildfolge). Reihenfolge: Tal (echtes Drohnenfoto) → Talseite → Dach/PV → Straßenseite → Haustür Whg. 2 → Whg. 2 → 3 → 1 → 4 → 5, jede Wohnung endet auf Balkon/Terrasse. Auf der Seite stehen nur: Sprungleiste (Haus, Wohnung 1–5), Schild (Wohnung · Geschoss · m² / Raum), Knopf „Abspielen" (scrollt von selbst), KI-Hinweis, Fußzeile mit KI-Hinweis und Impressum. Alte Seite mit Reitern/Raumlisten/Grundrissen und die Videos `video/w1–w5.mp4` sind entfernt (in der Git-Historie bis Commit 9d2b248).
- **Clip-Prüfung 02.12. (alle 20 Clips an je 12 Bildern durchgesehen):** x1 erfand zwischen Drohnenfoto und Haus eine fremde Landschaft → der Flug beginnt jetzt mit dem echten Talfoto als Standbild (`img/r/tal-original.webp`), x1 nur noch die letzten 1,7 s (Haus erscheint). w2a sprang am Ende → auf 0–4,7 s gekürzt. w1b und w4b verformten den Raum in der Mitte → w1b 0–2,3 s, w4b ab 4,0 s. Die Schnitte stehen als `TRIM` in `bau.py`. Bekannte kleine Schwächen, bewusst belassen: x2 Haus kurz hinter Bäumen; w2c und w5c wechseln beim Hinaustreten von Tag auf Abendsonne; w3b Balkonmöbel wechseln; w4c fliegt durch den Glaseckpfosten. Die übrigen Clips sind sauber. Vercel: Builds per Ignored Build Step auf Branch objekt-am-hagen-21 begrenzt (erledigt).
- Plan-Referenzen bei Higgsfield hochgeladen: Nord d5d926ff-c9b2-409c-b033-8bd196460c9a, Ost 6133e098-12ba-489d-b45b-02e6bd4337af, Süd 8276380f-0e8a-4699-a511-ad78ee224adb, West b27ada6f-2c69-4369-961d-7ead94ada1f5, Stil b77b61bc-e5e4-4822-906c-232debb7a886.
- Vercel: Projekt baut auch auf fremden Branches und scheitert dort (roter Check, harmlos) → Builds auf Branch objekt-am-hagen-21 begrenzen (offen).

## Arbeitsliste (Stand 01.12.2026 abends)

Flug/Außen:
1. Außenbild `aussen-vorne`: Ostfassade ok (Ali-Korrektur), aber Nordfassade wirkt zu kurz/würfelig und Tür W2 am falschen Ende → Nordfassade lang, Tür W2 bei ⅓ von der Ostecke.
2. Flug e2 (Haustür) neu: von Ende e1 (Straßenansicht, stimmt mit Plan) direkt zur Tür W2; neues Nahbild dieser Tür; e3 (Tür auf → Windfang → Flur) neu daran anschließen. Alte Versuche (Clips 7789bcb6/2c4440aa, Bilder k3–k6, m1/m2) verworfen.
3. ~~Formular entfernen~~ erledigt 01.12. Offen: Lage-Foto `lage-tal` hat unten einen schwarzen Balken → sauber zuschneiden; prüfen, ob es die Blickrichtung der Glasfront zeigt (sonst eines von Marvins Fensterfotos nehmen).

Raumbilder (unabhängige Prüfung, Befunde selbst gegen Ansicht Süd bestätigt; voller Bericht: docs/objekte/am-hagen-21-pruefbericht-raumbilder.md):
4. NEU: w5-essen (Dachterrasse 71 m² mit Glasgeländer fehlt), w5-kueche (Dublette w4-kueche), w5-elternbad (Dublette w2-bad, zu groß), w2-elternbad (gleiche Komposition wie w2-bad).
5. W1 erhöht (~3 m über Gelände, über Garagen): w1-glas, w1-kochen mit überdachter Terrasse + Geländer davor und Höhenversatz.
6. W3-Balkon ist OFFEN (keine Decke): w3-balkon, w3-arbeiten (Schiebetür 3,00 m statt ganze Wand), Rundgang w3.mp4 neu.
7. W4-Balkon liegt unter der W5-Terrasse, Geländer gerade mit Knick: w4-balkon; Rundgang w4.mp4 ohne Kamin.
8. Leicht: w1-kind2 (zwei Nordfenster), w1-flur (gespiegelt, G.-WC links), w1-schlafen (Fenster BRH 1,00), w1-elternbad (kleiner), w1-kind1 (Absturzsicherung), w3-bad/w5-bad (Balkon vor dem bodentiefen Fenster), SW-Ecke schräg statt 90° (w2/w4/w5-glas, prüfen ob nötig).
9. Texte: W3 „Kind / Arbeiten“ (Plan: Kind), W5 Dachterrasse „umlaufend“, w5-glas „morgens“ vs. Sonnenstand.
10. Danach Rundgänge w1/w3/w4 neu, Gesamttest Desktop/iPhone, Live-Check.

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
