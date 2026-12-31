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
- **Vorgabe Marvin 02.12.: Jede Wohnung und jede Einrichtung im Objekt soll einheitlich aussehen.** Eine gemeinsame Linie für alle fünf Wohnungen: cremefarbene Wände, helle Eiche, Sand-/Creme-Textilien, Akzente nur in Terrakotta/Rost und Cognac-Leder, schwarze Armaturen; kein Grün, Blau, Mint oder Graugrün an Möbeln, Fronten, Fliesen und Textilien (Pflanzen bleiben). Stilreferenz für jede neue Bildbearbeitung: w5-wohnen (Job 687c3074-d0f7-4464-a8dc-9119b1f7cc04) als zweites Referenzbild mitgeben. Dafür 17 Bilder umgefärbt (Raum, Fenster, Ausblick unverändert): w4-wohnen da23d4e6-ba0b-40f1-bfc6-1298fca8f041, w4-glas 5c0f14bc-c84b-48d9-bd6e-fcd33db243d5, w4-essen c021ace4-9a0d-4d59-92ed-863eeac7449a, w4-flur a84ed4a8-575d-4b86-a580-5a8d046b66fd, w4-kueche 68b3f23b-31ff-46fd-8763-20613a5de46d, w4-schlafen f46e630f-98de-41fb-abb7-7edaff26a3b8, w4-kind1 3903cc70-7ca9-4eb2-b2f1-c337aa956153, w4-kind2 bd9b38d2-3b1a-4ef0-b412-e49efe3c3503, w4-kind3 08a8290e-8b08-4adc-a0bf-9c104c4988ab, w4-arbeiten adbd5a44-2695-41b7-856f-da11ff31ee3f, w4-bad 0d9c4889-a33e-4761-b501-467ecbf4fbba, w4-elternbad 88d673dd-0d59-45df-8406-0c7080d6f0d5, w3-schlafen bb434a19-e040-4c76-883c-20df3e953679, w3-bad e1b6334d-f425-4f8a-97b7-61ed46ecbe58, w5-elternbad 4b627a51-670c-448a-8c1a-d1805dfb6955, w2-kind 513c8392-51ed-4f6e-8903-00c6a658e789, w1-bad 662a410e-d169-4ad2-9e55-ab6b71f2f963. Dabei w4-kueche: Hecke vor dem Fenster entfernt (Obergeschoss), w1-bad: Gegenlicht beruhigt. Flugclips Wohnung 4 danach neu (w4a b5c34bc4-034d-4869-9ab4-b78edd4b7abf, w4b dfdd2922-c696-48ee-9b82-5bdd94bdb141, w4c 5bb80c0b-03c7-4149-9528-ae5d18f8c5df).
- **Entscheidungen Marvin 02.12. mittags:** (1) Geländer aus Glas, wenn die Pläne es so vorsehen. Prüfung: Ansichten Süd/West beschriften die Bauteile mit „OK Geländer" (+6,78 / +3,94 / +1,00 / −2,26) und füllen sie im selben hellen Ton wie die Fensterscheiben, nicht im Putzton der Wand; ein Material steht nicht in Worten im Plan, das Kunden-Rendering zeigt Glas → Glasgeländer bleiben. Im Grundriss EG steht am Balkon W2 zusätzlich „Umlaufende Brüstung" → Ali bei der Freigabe einmal bestätigen lassen. (2) Echte Kamerafahrten nur für die Haupträume Wohnzimmer, Schlafzimmer, Küche, Balkon; alle übrigen Räume (Bäder, Kinderzimmer, Arbeiten, Flur-Details, Essplatz) bleiben Standbild mit langsamer Zufahrt. Dafür 8 Fahrten aus je einem Startbild in Auftrag: Schlafen W1–W5, Küche W4/W5, Wohnen W3 (IDs in `docs/objekte/am-hagen-21-flug/jobs.txt`).
- **Antworten Marvin 02.12. (Rückfragen):** Licht überall Tag (keine Abendsonne) → w2-balkon und w5-terrasse auf Tageslicht umgerendert, Clips w2c und w5c neu. Reihenfolge der Wohnungen bleibt 2, 3, 1, 4, 5. Beschriftung nach meinem Ermessen: Schild (Wohnung · Geschoss · m² / Raum), Sprungleiste und „Abspielen" bleiben. Ausblick: Vergleich gezeigt (Originalfoto, jetzige Fassung, Variante mit Original hinter der Glasfront, Job 77023b0c-4fd4-4c72-9a84-af44b9dee78f), Entscheidung steht noch aus.
- **Ausblick neu (Marvin 02.12., „sieht super aus"):** Marvin hat vier weitere Originalfotos mit blauem Himmel geschickt (Fenster weit, Tal Mitte, Tal links, Drohne). Verbindliche Ausblick-Referenz für jedes Bild mit Glasfront sind ab jetzt die Higgsfield-Uploads Tal Mitte 9fa50e81-faaf-4c90-b3ec-fa2cc186f474 und Fenster weit 6a7e5cd0-212f-4695-a6d2-3aa06564d8ec (Tal links 93f49103-462c-414e-b210-c96fa8b3b4bd): grünes Feld mit Fahrspuren, dunkles Schieferhaus mit weißem Anbau und Tannengruppe, braunes Haus mit Zypresse, beiges Feld, Höhenzug, blauer Himmel mit weißen Wolken, keine Stromleitung, keine erfundenen Häuser. 19 Bilder damit neu gerendert (Einrichtung unverändert; IDs in `docs/objekte/am-hagen-21-flug/jobs.txt`), 15 Flugclips neu in Auftrag. **Der Scrollflug hält vor jeder Glasfront an** (Marvin): Kapitel mit `h: 1` (w2b, w3-arbeiten, w1c, w4b, w5b; `HALT` in `bau.py` und Vorlage) bleiben am Ende 0,55 Einheiten stehen.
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

## Stand 02.12.2026 abends: neuer Ausblick in allen Fahrten, Halt vor der Glasfront
- Alle 15 Wohnungs-Fahrten (w2a–w5c) neu gerendert mit dem Talblick aus Marvins Originalfotos (blauer Himmel); Job-IDs in `docs/objekte/am-hagen-21-flug/jobs3.txt`.
- 8 Hauptraum-Fahrten (Schlafen W1–W5, Küche W4/W5, Wohnen W3) sind jetzt echte Kamerafahrten; Nebenräume bleiben Standbild mit langsamer Zufahrt.
- Der Scrollflug hält vor jeder Glasfront an (Kapitel mit `h:1`: w2b, w3-arbeiten, w1c, w4b, w5b); getestet Desktop + iPhone.
- Schnitte (`TRIM` in bau.py): x1 nur Schluss, w2a und w3a 0–2,9 s (danach Sprung bzw. falscher Raum), w2c ab 3,6 s, w3-wohnen 0–3,6 s.
- Offen: Flur-Startbilder zeigen klein noch den alten Ausblick; W2-Balkon hat weiße Brüstung mit Glasaufsatz (Ali fragen: Glasgeländer oder „Umlaufende Brüstung“ laut Grundriss EG); Freigabe aller Bilder durch Ali.

## Nachtrag 02.12.2026: Balkon W2 und Flure W2/W5
- Balkon W2: weiße Brüstung durch reines Glasgeländer ersetzt (Bild 9c007840), neue Fahrt w2c nur aus diesem Startbild (Job d3d9d71b), ohne Schnitt.
- Flur W2 und W5: Bild mit neuem Talblick bei Tag (W5 vorher Abendlicht). Flur ist jetzt Standbild mit Zufahrt (`w2-flur`, `w5-flur`); die alte Fahrt w2a entfällt, w5a läuft erst ab 2,0 s (Kapitel „Wohnen“).
- Higgsfield-Credits sind aufgebraucht (0,2 übrig). Flure W1, W3, W4 zeigen in der Fahrt weiter klein den alten Ausblick (Tag, kaum zu unterscheiden) – Bilder dafür konnten nicht mehr gerendert werden.

## Rückmeldung Ali 02.12.2026 (über Marvin)
- Ali hat in der Nordansicht das Balkonband im Dachgeschoss (OK Geländer +6,78 m, von links neben dem Eingang bis über die rechte Hausecke) markiert: „Der Balkon muss nach vorne raus“. Auslöser war ein älteres Außenbild (beleuchtete Fenster, Band fehlt in der Mitte), das nicht von der Live-Seite stammt; Herkunft offen.
- Live-Stand (Fahrten x3/x4) zeigt das Band bereits durchgehend. Marvin: nichts erneuern, solange es dem Plan entspricht.
- Offen bei Ali: Band als Glasgeländer (so gerendert) oder geschlossene Brüstung (so im Plan gezeichnet)? Vor neuen Außenfahrten klären.
- Marvin lädt am 03.12. Higgsfield-Credits auf (Empfehlung 300–400). Dann: Planabweichungen außen, Flur-Fahrten für alle 5 Wohnungen, durchgehende Fahrten statt Überblendungen.

## 03.12.2026: Rundfahrt innen ausgebaut (459 Credits geladen)
- Flurbilder W1, W3, W4 mit neuem Talblick; alle fünf Flure sind wieder echte Fahrten vom Eingang in den Wohnraum (w1a–w5a neu). W3, W4, W5 laufen ohne Schnitt; W2 springt bei 3,3 s (zwei Kapitel w2a 0–2,9 s und w2a2 ab 3,7 s mit Überblendung), W1 bei 4,2 s (0–3,9 s, dann Überblendung in w1b).
- Essplatz W2 und W4 sind jetzt Kamerafahrten (W2 nur 0–3,8 s, danach wächst eine Pflanze ins Bild).
- Außen noch unverändert: wartet auf Alis Antwort Glasgeländer oder geschlossene Brüstung.

## 03.12.2026 mittags: Aufbau des Hauses am Anfang, Seite nur noch Objekt
- Marvin: vor dem Drohnenflug soll das Haus „von 0“ entstehen, wie ein Zeitraffer, nur schneller. Umsetzung: aus dem Süd-Keyframe (69883fb3) zwei Bilder (leeres Baufeld cb4ca48d, Rohbau ed2f80d5), zwei Clips mit fester Kamera (aufbau1 leer→Rohbau, aufbau2 Rohbau→fertig). Reihenfolge: Talfoto → Aufbau → x2 … (x1 entfällt). Tempo 0,6 (`TEMPO` in bau.py), Handy-Ausschnitt aufs Haus (`CX`, drittes Argument von frames2.sh).
- Marvin: „Auf der Seite soll wirklich nur das Objekt sein“, höchstens klein Wohnung/m²/Raum. Schriftzug oben links ausgeblendet, Schild klein („Wohnung 2 · 160 m²“ + Raum), keine Geschossnamen mehr. Sprungleiste, Abspielen-Knopf und KI-Hinweis bleiben.
- Flur W2 neu ohne Sprung (nur Startbild), Flur W1 neu (0–3,8 s), Essplatz W4 mit mehr Bewegung.
- Hinweis: Auf dem Grundstück steht heute ein Altbau; das leere Baufeld ist KI-Visualisierung.
- Nachtrag 03.12.: Sprungleiste und Abspielen-Knopf auf Marvins Wunsch ausgeblendet (CSS in der Vorlage, Elemente bleiben im HTML). Sichtbar sind nur noch das kleine Schild und der KI-Hinweis.
- Schlussprüfung 03.12. (alle 53 Kapitel als Übersicht): Arbeiten W5, Bad W5 und Bad W3 zeigten noch den alten dunstigen Ausblick mit tiefer Sonne → neu mit Talblick bei Tag.
- Nachtrag 03.12.: Sprungleiste auf Marvins Wunsch wieder eingeblendet (kleiner), Abspielen-Knopf bleibt aus. Alle sechs Sprünge getestet (Desktop + iPhone).
- Nachtrag 03.12.: Auf Marvins Wunsch beginnt der Aufbau mit dem heutigen Altbau: Bild aus dem Baufeld-Bild + zwei echten Fotos des Altbaus (ca190a6d), Clip aufbau0 Altbau→Baufeld (Abriss, Job 031e73b0), dann aufbau1/aufbau2 wie bisher. Am Ende steht nur das neue Haus.
- Marvin 03.12.: Ali Oduncu ist weiterhin Geschäftsführer der Grünovia GmbH (die Meldung aus Registerauskunftsseiten trifft laut Marvin nicht zu). Freigabe und Referenz-Erlaubnis kommen also von ihm. Fragen an Ali (Geländer Glas/Brüstung, Flächen, Einrichtungsstil, Planabweichungen, Freigabe + Referenz) hat Marvin als WhatsApp-Entwurf erhalten; Antwort steht aus.

## 03.12.2026 nachmittags: Antwort Ali, Anfang korrigiert auf „Umbau und Erweiterung“
- Ali (über Marvin): Glasgeländer stimmen, Wohnflächen stimmen. Offen von ihm: Einrichtungsstil, sonstige Auffälligkeiten, Freigabe der Bilder, Erlaubnis als Referenz.
- Wichtig: Die Pläne heißen „Umbau und Erweiterung eines Wohnhauses“ (orange architektur, Plan 4023, 23.11.2026; Legende Neu/Abriss, gestricheltes altes Satteldach). Der Altbau wird also nicht komplett abgerissen. Der Zeitraffer mit Komplettabriss (aufbau0 + aufbau1) wurde deshalb ersetzt durch aufbau01 (Job b23eb734): Altbau wird eingerüstet, Dach kommt runter, Neubau wächst um den Bestand. Danach aufbau2 (Rohbau → fertig). Alte Clips liegen noch in scratchpad/flug/clips.
- Südansicht gegen Plan geprüft: Geschosse, Fensterraster, Garagen, Carport, Terrassenstaffelung stimmen. Kleine Abweichungen (oberstes Balkonband läuft rechts etwas weiter, links mehr Stützen als gezeichnet) bleiben, Neurendern lohnt nicht.
- Marvin: „Es muss perfekt sein, damit er weitere Immobilien bei uns bucht, für einen höheren Preis.“

## 03.12.2026: Rückmeldung Ali (über Marvin) – inhaltlich abgenommen
- Der Altbau wird saniert, der Neubau laut Plan wird an den Altbau angebaut, sodass ein einheitliches Objekt entsteht – „so wie du es schon gemacht hast“. Der Anfang (aufbau01 + aufbau2) bleibt so.
- Glasgeländer und Wohnflächen stimmen. Der Einrichtungsstil gefällt ihm.
- Ali darf alle Bilder verwenden. ONYX darf die Seite als Referenz benutzen.
- Seite bleibt noindex, bis Marvin sagt, dass sie öffentlich auffindbar sein soll.
- Danach offen: Rechnung (Vertriebs-Chat; Steuersatz im CRM klären), Leitfaden für Bauträger-Objekte (Drive, ONYX Studio), zwei weitere Objekte von Ali.
- Marvin 03.12.: Übergabetermin mit Ali am Montag (07.12.2026), dort auch Zahlung. Danach entscheidet Ali über Objekt 2. Der Bau-Zeitraffer am Anfang der Seite war bewusst ein Extra, um ihn bei den nächsten Objekten als eigenen Posten zu verkaufen.
- Ali 03.12. (Foto vom Weg unterhalb, Altbau-Giebelseite, Finger zeigt auf den Hang links Richtung Tanne): bis dahin geht der Anbau. Passt zur Südansicht im Plan (Altbau im rechten Teil, gestrichelter alter Giebel; Neubau nach Westen Richtung Tannen) und zur Darstellung auf der Seite. Keine Änderung nötig.

## 04.12.2026: mehr Fläche, langsamer, Handy breiter
- Marvin: „Kamerafahrten größer, mehr von der Wohnung sehen, nicht so schnell; längere Fahrten, nicht mehr Räume, sondern mehr Fläche.“
- Handy: Bildfolgen m jetzt 4:5 (768×960) statt 9:16 (608×1080), in voller Breite gezeigt, darüber/darunter dieselbe Szene weichgezeichnet. Man sieht ca. 45 % statt 32 % der Bildbreite. Standbilder ebenso (Ausschnitt im Browser).
- Tempo: Scrollweg je Bild n/30 statt n/42 (ca. 40 % langsamer), Mindestlänge 0,6; Standbild-Zufahrt nur noch 6 % statt 10 %.
- Je Wohnung eine lange Weitwinkel-Fahrt (12 s, 16-mm-Look, nur Startbild) durch Wohnen/Essen/Kochen: w2-lang, w3-lang, w1-lang, w4-lang, w5-lang (Jobs in jobs3.txt). Ersetzen w2a2 + w2-essen, w3-wohnen, w1b, w4-essen; bei W5 zusätzlich nach dem Flur. Schnitte: w2-lang 0–11 s, w5-lang 0–6 s (danach Fahrt durch die Glasscheibe auf eine Steinterrasse).
- Nachtrag 04.12.: Marvin: „wie wenn man in echt in die Wohnung reingeht und im Wohnzimmer einen Komplettblick hat“. Flur-Fahrten w1a–w5a aus dem Ablauf genommen (Dateien bleiben in scratchpad/flug/clips); jede Wohnung beginnt mit der langen Weitwinkel-Fahrt durch den Wohnbereich. W2 beginnt weiter mit der Haustür (x5) und überblendet in den Wohnbereich. 48 Kapitel.
- Fehler behoben: Sprungleiste landete mitten in der Überblendung (man sah kurz den Balkon der vorigen Wohnung). Sprungziel liegt jetzt hinter der Überblendung.
- Nachtrag 04.12.: Marvin: Fahrten sollen nicht direkt wechseln, sondern weiterfahren. Überblendung 0,16 → 0,5 Einheiten; währenddessen fährt das vorige Bild mit leichter Zufahrt (bis 5 %) weiter, die neue Fahrt läuft schon los (vorher stand sie bis zum Ende der Überblendung still).
- Nachtrag 04.12.: Marvin: Wohnzimmer W5 länger zeigen, ganzer Raum. Neue Fahrt w5-lang (Job 43ae8854, 15 s, bleibt im Raum, langsamer Schwenk über Sofa, Glasecke, Essplatz), ohne Schnitt. Alte 12-s-Fahrt liegt in scratchpad/flug/clips/alt3.
- Nachtrag 04.12. (Desktop): Marvin: Szenen sollen sich nicht so schnell ändern, Tempo wie in seinem Referenzvideo (63 s, ca. 22 Szenen ≈ 3 s je Szene; nur als Tempo-Maß genutzt, kein Material übernommen).
  - Scrollweg je Bild n/22 (vorher n/30), Standbilder mindestens 1,0 Einheit; W5-Wohnzimmer zusätzlich Tempo 1,3.
  - Desktop (Maus/Trackpad): Scroll-Bremse, höchstens 0,4 Einheiten/s, Ziel läuft max. 1,5 Einheiten voraus. Gemessen bei schnellem Dauerscrollen: Standbild ca. 2,5 s, Kamerafahrt ca. 5 s, lange Wohnzimmerfahrt ca. 8–9 s. Handy unverändert (natürliches Wischen).
  - Browser-Cache: Bilder werden 7 Tage gecacht (vercel.json). Bildpfade tragen jetzt ?v=<Hash je Kapitel>, damit neu erzeugte Fahrten sofort geladen werden.
- Nachtrag 04.12.: Drohnenflug langsamer (Marvin: Haus und Umgebung besser sehen). TEMPO x2 2,0, x3 2,0, x4 1,8, x5 1,3. Gemessen Desktop bei schnellem Scrollen: x2 ca. 10 s, x3 ca. 10 s, x4 ca. 9 s, x5 ca. 7 s.
- Nachtrag 04.12.: Marvin: Das bestehende Haus (wird saniert und angebaut) soll am Anfang deutlich stehen, damit er Ali „vorher“ und dann „nachher“ zeigen kann. Neues Kapitel „altbau“ (Standbild, Bild ca190a6d, Schild „Bestand heute“, mit Halt) vor dem Umbau-Zeitraffer. Drohnenflug wieder etwas schneller: TEMPO x2/x3 1,6, x4 1,5, x5 1,1 (gemessen ca. 7–8 s je Abschnitt am Desktop).
- Nachtrag 04.12.: Marvin: Drohnenflug wie mit einer echten Drohne über das fertige Haus. Neuer 15-s-Flug drohne-b (Job 57688e2e, nur Startbild = Süd-Keyframe, ruhiger Steigflug auf das Haus zu bis über das Dach) ersetzt x2; schließt nahtlos an den Zeitraffer an, danach Überblendung in x3. Variante drohne-a (Start+Ende, Orbit zur Straße) verworfen: Gebäude verwandelt sich in der Mitte in einen anderen Bau. Gemessen Desktop: drohne-b ca. 11 s.
- Nachtrag 04.12.: Marvin: Haus selbst mit dem Zeiger umrunden. Neue Drehansicht: Eintrag „Ums Haus drehen“ (Handy „Drehen“) in der Leiste öffnet Vollbild; Ziehen mit Maus/Finger, Mausrad oder Pfeiltasten dreht, Esc/× schließt. Grundlage: Umrundung orbit (Job afe27b78, 15 s), verwendet 7,6–15,1 s (75 Bilder, 10/s): von der Westseite über die Talseite zur Ostseite. 0–7,5 s verworfen (erfundene Berge im Hintergrund, Kamera schwenkt zurück). Keine volle 360°-Runde – dafür reichte das Material nicht (Nordseite würde die KI erfinden).
- Nachtrag 04.12.: Marvin: auch ums alte Haus drehen. Umrundung orbit-alt (Job d4916ede, 15 s, Start = Altbau-Bild ca190a6d, ganz verwendet, 151 Bilder): Gartenseite → Giebelseite → Dachseite → andere Seite, ohne Sprung. Drehansicht hat jetzt oben den Umschalter „Heute | Fertig“; wer sie beim Altbau/Umbau öffnet, startet bei „Heute“, sonst bei „Fertig“.
- Nachtrag 04.12.: Marvin: Scrollflug soll anhalten, wenn er anhält, Übergänge schöner. Desktop-Bremse: Vorlauf 1,5 → 0,22 Einheiten, Auslauf schneller (Faktor 12 statt 4): Nachlauf gemessen ca. 0,7 s statt bis 4 s; Tempo je Szene unverändert (~2,5 s Standbild). Bleibt man in einer Überblendung stehen, läuft sie zügig zu Ende (oder zurück, wenn erst <35 %). Blende 0,6 Einheiten, doppelt geglätteter Verlauf, neues Bild zieht beim Einblenden leicht zurecht (3,5 % Zoom).

## 04.12.2026 nachmittags: Korrekturen nach Alis Rückmeldung (Talseite, Aufzug)
- Ali: 2 Außenstellplätze fehlten, die 4 Garagentore waren nicht gleich; Zufahrt muss erkennbar sein; Aufzug soll deutlich sichtbar sein; 3 Eingänge, der Eingang zu den Obergeschossen mit Aufzug hat eine Außentreppe. Grundlage: Grundriss -2. UG (Plan 4001: Stellplatz 1–4, Außenstellplatz West neben Treppe, Außenstellplatz Ost beim Aufzug, Zufahrt von Süd/West) und Ansicht Ost (4022).
- Neues Talseiten-Bild 5b84c761 (über 84573752): 4 gleiche Tore, Haupteingang 21, Tür Abstellraum, Aufzugturm an der Ostecke, Außentreppe, 2 Außenstellplätze, gepflasterte Zufahrt von der Straße. Neuer Rohbau a4796057.
- Neu gerendert: aufbau01 (34f4c781, Altbau → Rohbau), aufbau2 (52eb05a4, Rohbau → fertig), drohne-b (7dbfa447, nur 0–7 s, danach erfindet die KI einen zweiten Baukörper), Drehansicht „Fertig“ orbit (d26db50a, 0–9,5 s). Alte Clips in scratchpad/flug/clips/alt3/*-vor-garagen.mp4.
- Neue Szene „Treppenhaus mit Aufzug“ (Bild f0cbb089) vor Wohnung 4: Aufzugtür aus Edelstahl, Treppe nach oben.
- Offen/mit Ali prüfen: Straße vor dem Vorplatz ist aus Planlage (Zufahrt von Süden) abgeleitet; Lage des Aufzugs innen vereinfacht dargestellt.
- Nachtrag 04.12. abends: Marvin: „wenn es so im Plan steht, so machen“. Neue Szene „Eingang Obergeschosse · Aufzug“ (Bild c2e6149b, Blick von Osten nach Ansicht Ost 4022): Aufzugturm mit Edelstahltür, Außentreppe an der Ostseite hoch zum Eingang der Obergeschosse mit Vordach, dazu 4 Tore und die beiden anderen Eingänge. Steht vor „Treppenhaus mit Aufzug“ am Anfang von Wohnung 4. Luftbild x3 geprüft: zeigt Nord-/Westseite, Aufzug dort richtigerweise nicht sichtbar.

## 06.12.2026: volle 360°-Runde ums fertige Haus, Zoom
- Marvin: Kunde soll das fertige Haus einmal komplett rundum sehen und mit der Maus herumgehen; Zoom rein/raus. Altbau-Drehansicht bleibt wie sie ist.
- 4 Keyframes aus gleicher Drohnenposition (ca. 20 m Höhe, 45 m Abstand), je Seite gegen die Planansicht geprüft: S ca85caeb, O a9a0e547 (Ansicht Ost 4022: Aufzug, Außentreppe), N 40e59b2c (Ansicht Nord), W b15605bd (Ansicht West: Terrassen am Hang).
- 4 Übergänge (je 8 s): S→O 7a044bc0, O→N 4f43d264 (Neuversuch, erster sprang), N→W 4621b3d0, W→S 7160f65c (nur 4,3–7,9 s, erster erfand Berge). Zusammengesetzt zu clips/rund360.mp4 (27,3 s, 273 Bilder, 10/s), Drehansicht „Fertig“ dreht endlos (rund: 1).
- Zoom in der Drehansicht: Mausrad hoch/runter oder Trackpad-Pinch (zum Zeiger hin), Plus/Minus-Knöpfe unten links, Doppelklick, Zwei-Finger-Pinch am Handy; bis 300 %, bei Zoom senkrecht ziehen = verschieben. Waagerecht ziehen/scrollen = drehen.
- Nachtrag 06.12.: Marvin: im Drohnenflug stand eine Wohnung/ein Aufbau auf dem Dach – laut Plan endet das Haus mit dem Flachdach mit PV. Drohnenflug drohne-b neu (Job 6406d884, 10 s), verwendet 0–3,9 s (danach flacher Kasten hinter der PV), Tempo 2,8. Zeitraffer, Luftbild und 360°-Runde geprüft: kein Dachaufbau.

## 06.12.2026 – Schnitt der Wohnungen zeigen, neuer Schluss (Marvin)
- Je Wohnung beginnt der Rundgang mit einer Fahrt „Wohnungstür → Flur → Wohnen/Küche" (Kapitel w1-tuer … w5-tuer). Die Türbilder sind nach den Grundrissen gebaut (W1: links Gäste-WC, rechts Kind 2, geradeaus Kochen/Essen; W3: rechts Schlafen, links Bad/Kind, vorne WC, Abzweig rechts ins Wohnen; W4/W5: breiter Flur, Türen beidseitig, geradeaus Wohnen, Küche rechts; W2: letztes Bild von x5).
- Reihenfolge je Wohnung: Tür/Flur → Wohnen/Küche → Glasfront → Balkon, danach Schlafen, Bäder, Kinderzimmer.
- Ausnahme W5: Nebenräume vor Glasfront/Dachterrasse, denn die Seite endet mit dem Flug von der Dachterrasse übers Tal (w5-ausflug, Landschaft unverändert aus dem Terrassenbild nach Marvins Fotos).
- Die KI springt am Ende der Fahrten ins Zielbild: deshalb TRIM in bau.py (w2-tuer 3,3 s, w1-tuer 7 s, w4-tuer 8,5 s, w5-tuer 8,8 s). Job-IDs in docs/objekte/am-hagen-21-flug/jobs3.txt.

## 06.12.2026 (2) – Räume dürfen sich nicht widersprechen (Marvin)
- Marvin: Couch stand in einer Fahrt Richtung Regal, in der nächsten gespiegelt vor dem Fernseher. Ursache: jede Fahrt ist ein eigenes KI-Video ohne gemeinsames 3D-Modell.
- Regel ab jetzt: je Wohnung nur EINE Fahrt durch den Wohnbereich (ab Wohnungstür, nach Grundriss). Kein Raum kommt zweimal vor. „Lieber weniger Räume, dafür passend zum Plan."
- Entfernt aus der Seite (Bildfolgen liegen noch in f/): w1-lang, w1c, w2-lang, w2b, w4-lang, w4-kueche, w4b, w5-lang, w5-kueche, w5b. W3 bleibt (Eingang und Wohnfahrt passen zusammen).
- Vor jeder Wohnung der Zugang: W3/W4/W5 „Treppenhaus mit Aufzug" (Standbild treppenhaus, Kapitel w3-trh, treppenhaus, w5-trh), W2 Haustür (x5), W1 neues Bild w1-eingang (Außentreppe von der Straße hinunter zur Tür WE1, laut Grundriss UG1).

## FESTE REGEL (Marvin, 06.12.2026): Nur der Plan entscheidet, nie die KI
Gilt für dieses und jedes weitere Objekt.
- Gezeigt wird nur, was in den Plänen und Unterlagen steht, die Marvin schickt (Grundrisse, Ansichten, Lageplan, Baubeschreibung, Fotos).
- Die KI darf nichts dazuerfinden: keine Stellplätze, Zufahrten, Türen, Treppen, Dachaufbauten, Nebengebäude, Räume, Fenster.
- Jedes Bild und jede Fahrt wird vor dem Einbau gegen den Plan geprüft. Was nicht im Plan steht, wird entfernt oder die Szene wird nicht gezeigt. Lieber weniger zeigen.
- Schweigt der Plan zu etwas, das im Bild sichtbar wäre (z. B. Aussehen einer Außentreppe), wird Marvin gefragt. Er entscheidet oder fragt den Kunden. Keine Annahme der KI.
- Frei bleibt nur, was ausdrücklich als Vorschlag gilt: Möblierung, Bepflanzung, Wetter und Licht.
- Anlass: Die KI hatte auf der Westseite der Drehansicht einen Stellplatz mit Auto ohne Zufahrt erfunden. Laut Ansicht Ost und Lageplan parken Autos nur auf dem Garagenhof Süd. Das Auto wurde am 06.12. aus den Bildern 210–253 der Drehung retuschiert (Original: clips/rund360-mit-auto.mp4).
- 06.12. abends: Eingangsbild W1 (w1-eingang) wieder aus der Seite genommen. Plan UG1 zeigt eine gerade Treppe mit 14 Stufen x 19 cm (rund 2,66 m), quer zur Fassade, von der Straße HINUNTER zur Tür WE1, schmal, neben/unter dem neuen Anbau („Untersicht Anbau Neu“). Das KI-Bild zeigte sie längs der Fassade mit offenem Vorplatz. Neues Bild nur nach diesem Plan und nach Rückfrage bei Ali.

## 09.12.2026: Außenbereich neu nach Plan, 360° in jeder Wohnung
Vorgabe Marvin: „Es muss diesmal 1000 % stimmen … jeder Parkplatz hat da zu stehen, wo er eingezeichnet ist.“ Grundlage: Entwurf orange architektur, Planstand 23.11.2026 (Lageplan, Grundrisse -2.UG bis DG, Ansichten Nord/Ost/Süd/West). Job-IDs in `docs/objekte/am-hagen-21-flug/jobs3.txt`.
- **Südseite** Tor für Tor nach Grundriss -2.UG (4001) und Ansicht Süd: Außenstellplatz West | Westtreppe | Tor 1 | Tor 2 | Tor 3 doppelt breit (Stellplatz 3, 14,47 m²) | Tor 4 unter dem mittleren Fensterfeld | Tür HAR | Tür Abstellraum | Aufzugsturm (grün wie im Rendering der Architektin) | ummauerter Stellplatz Südost. Abweichung von der Zeichnung nur auf Marvins/Alis Ansage: Stellplatz 1+2 mit Tor statt offen (vier Garagen, alle zu). **Nachtrag 09.12. abends (Marvin): „4 Garagentore alle gleich in gleicher Größe und diese 2 Stellplätze. Dann passt alles.“** → vier gleich große Tore direkt nebeneinander (im Grundriss ist Stellplatz 3 breiter, 14,47 m²), Außenstellplatz West und ummauerter Stellplatz Südost bleiben. Lokal retuschiert (tore_gleich.py), nicht per KI.
- **Ostseite** nach Ansicht Ost (4022) und Ali: Von der Straße (+253,70) Stufen an der Ostwand HINUNTER, am Eingangspodest EG (±0 = +252,80) vorbei bis ca. +249,3, also über dem Stellplatz (+247,30). Eine Treppe vom Stellplatz hinauf zur Straße gibt es nicht (war im ersten Bild falsch). Stellplatz ummauert, nur von der Zufahrt Süd.
- **Nordseite**: Eingang WE 2 einflügelig mit Glasseitenteil, fast ebenerdig (2–3 Stufen); rechts daneben die Treppe hinunter zu Wohnung 1 (Plan -1.UG: 14 Stufen x 19 cm, „ZUGANG“ → „EINGANG WE 1“). Im Bild ist diese Treppe kürzer/flacher als 2,7 m – Ali bei der Freigabe zeigen. Doppelgarage an der Straße (Nordost, Lageplan). Oberstes Geschoss zurückgesetzt mit Brüstungsband (Marvin: „oben ist doch ein Haus drauf … richtig gewesen“).
- **Treppenhaus**: Aufzug rechts, Treppe links (Marvin).
- **Drehansicht außen** (rund360): Süd→Ost, Ost→Nord und West→Süd als KI-Fahrt; Nord→West als Überblendung der geprüften Standbilder (die KI erfand dort eine zweite Garage am Westende).
- **360° in jeder Wohnung** (w1–w5-rund, Knopf „Rundum drehen“ zeigt die Drehung der aktuellen Wohnung): je zwei Hälften zwischen Blick nach vorn (Ende der Eingangsfahrt) und einem plangeprüften Blick zurück (nur Innenwände, Küche, Flur/Türen laut Grundriss). Erste Versuche ohne Rückbild erfanden Wände und in W3 eine Balkontür → verworfen.
- KI zählt Tore/Türen unzuverlässig: jedes Außenbild selbst nachzählen; überzählige Tore lokal mit OpenCV retuschiert (Skripte im Scratchpad: tor_weg.py, tor_plan.py).
- Hinweis für Bank/Bauamt: Die Seite bleibt KI-Visualisierung, kein Planungsdokument; maßgeblich sind die Pläne der Architektin.

## 09.12.2026 nachts: Grundstück, Garten, Straßen (Skizze von Marvin/Ali)
- Neue Unterlage: `docs/objekte/am-hagen-21-lageplan-skizze-garten-2026-12-09.jpg` (älterer Lageplan mit „Skizze“, Garten grün markiert, Straße blau gestrichelt). Älterer Planstand: OK Attika +9,30 m (aktuell +8,95), Terrasse mit „4 Stellplätze in 2.UG“ durchgestrichen, Aufzug an der Südostecke. Für das Gebäude gilt weiter der Planstand 23.11.2026.
- Grundstück laut Lageplan 23.11.: Flurstück 763; westlich des Hauses langer Gartenkeil „Eigentümer: Familie Oduncu – GARTEN“ (Grenzen 44,28 / 22,61 / 4,36 m), ganz im Westen 17,93 m²; nördlich zur Straße „geplante Grundstücksgrenze“ 159,49 m² (Zukauf von Flurstück 759, Stadt Gevelsberg). In Alis Skizze ist diese Fläche bis zur Straße als Garten mit grün markiert.
- Straßen: Nord = Asphaltstraße Am Hagen (läuft in der Skizze im Bogen um das Westende herum), Süd = Weg/Schotter entlang der südlichen Grenze.
- Aufzug: Planstand 23.11. (EG 4003, Lageplan) = Ostwand direkt neben Eingang; so ist es umgesetzt.

## 10.12.2026: Nordseite nach Alis Skizze
- Altbau (Ostteil mit Eingang WE 2 und Treppe hinunter zu WE 1) steht direkt an der Straße, Anbau (Westteil) springt ca. 1,5 m zurück, Beet davor. Passt zum Lageplan. Keyframe d4983f2f. Neu: Fahrten Ost→Nord, Nord→West, Überflug, Anfahrt Eingang (x3); Rundflug und Drehansicht neu zusammengesetzt.
- Dachgeschoss W5 laut Plan 4005: Balkon Nord ca. 1,28 m, Balkon 2 Süd ca. 1,1 m tief; große Terrasse nur im Westen (Balkon 1, 71 m²).
- Doppelgarage bleibt an der Nordostecke an der Straße (Lageplan, Flurstück 757).

## 15.12.2026: Korrekturen von Ali (WhatsApp über Marvin) – Bilder fertig, Videos warten auf Marvins OK
Grundlage: Plan 4001 (-2.UG END), 4002 (-1.UG), 4003 (EG), Ansicht Ost 4022, Titel-Rendering der Architektin (Ali: „Das ist die richtige Darstellung“), Alis Fotos der Ostseite. Job-IDs in `docs/objekte/am-hagen-21-flug/jobs3.txt`.
- **Ostseite:** Der bestehende Vorbau bleibt (Ali: „Bis auf den Aufzugsschacht ändert sich nichts an dieser Seite“). Keine Treppe an der Fassade. Laut Ansicht Ost/EG: Vorbau-Block mit Brüstung +0,90 vor Tür und Schachtfuß, schmaler Steg mit Geländer nach Norden, darunter Kellertür, an der Nordostecke 5 Stufen zur Straße. Fenster Ost: Spalte Treppenhaus (4 hohe), über der Tür OG+DG, daneben EG/OG breit + DG, im Neubauteil EG+OG.
- **Stellplatz Südost:** nicht am Gebäude, längs (2,5 x 5 m, Nord-Süd) an der Ostgrenze, südlich der Mauer; zwischen Stellplatz und Haus der Weg zur Aufzugstür (Eingang 246,96 an der Südseite des Schachts).
- **Westseite:** keine Treppe den Hang hinauf. Laut Plan 4001/4002: 19 Stufen zwischen Außenstellplatz West und Wand Stellplatz 1 hinauf auf Höhe -1.UG, von dort gerader Weg an der Nordseite bis EINGANG WE 1 (Ali: „Von Eingang UG bis Ecke an Gebäude gerader Weg und dann ca. 6 Stufen zwischen Stellplatz und Gebäudewand“).
- **Haus heute:** Das KI-Bild zeigte die Nordost-Ansicht des Altbaus vor der Südkulisse (Ali: „Der Blick aus dieser Ansicht passt überhaupt nicht“). Neu: Kapitel und Drehansicht „Haus heute“ nur aus Originalfotos (Süd, Ost, Nordost, Nord, oben). Zeitraffer startet mit Altbau von Süden nach echtem Drohnenfoto.
- **Wohnung 1:** Flur (11,23 m²) ist ein geschlossener Raum: links G.WC + schmale Tür, rechts Tür Kind 2 und Tür ins Kochen/Essen, geradeaus Wand. Bisher offener Durchblick ins Wohnen (falsch). Blick zurück: eine Tür zum Flur, Hochschränke an der Nordwand, kein Fenster in der Ostwand.
- **Treppenhaus (EG 4003):** Blick nach Süden: Haustür und Aufzug links (Ostwand), zweiläufige Treppe geradeaus mit Fenster am Podest, Wohnungstür rechts. Ersetzt „Aufzug rechts“ vom 10.12. (widersprach dem Plan).
- Bekannte Restabweichung: Osteingang auf dem Originalfoto hat links vom Aufzug Einzelfenster statt der hohen Treppenhausfenster.
- Videos gerendert und geschnitten (Marvin 15.12.: „Machen und dann live“). 360° Wohnung 1 = eine Hälfte vor und zurück (zweite Hälfte verworfen).

## 15.12.2026 abends: Rundflug entfernt, Ostseite Süd- und Ostansicht plangleich (Marvin)
- Marvin: „Du sollst es so machen, wie es auf den Plänen steht … nichts erfinden.“ und „Lass den Rundflug lieber weg, bevor du etwas erfindest.“
- Plan Ostseite (Ansicht Süd, Ansicht Ost, -1.UG, EG): keine durchgehende Treppe zur Straße, nur drei kurze Läufe (5 Stufen am Vorbau, 6 Stufen nördlich davon, 5 Stufen an der Nordostecke). Die lange Treppe in der Südansicht war erfunden → entfernt, auch im Zeitraffer (lokal überdeckt).
- Kapitel „Rundflug“ und der Anflug (drohne-b) sind raus. Stattdessen vier plangeprüfte Standbilder: Süd, Ost, Nord, West. Drehansicht „Haus fertig“ blendet nur noch zwischen diesen vier Bildern über (keine KI-Zwischenbilder).
- Weiter KI-Bewegung: Zeitraffer (feste Kamera), Anfahrt Eingang Nord (x3–x5), Fahrten in den Wohnungen.

## 15.12.2026 spät: Gesamtprüfung gegen die Pläne (Marvin: „alles prüfen und nach Plan korrigieren“, „an jeden Stellplatz muss man hinfahren können“)
- Nordseite (Ansicht Nord): fünf Fenster entfernt, die es im Plan nicht gibt; Auto samt Pflaster an der Nordwestecke entfernt (dort ist kein Stellplatz).
- Westseite (Plan 4001, Lageplan): Außenstellplatz liegt links neben der Treppe, die Zufahrt führt bis davor.
- Stellplätze laut Plan: 1+2 offen unter der Terrasse, 3 und 4 mit Tor, Außenstellplatz West, Stellplatz Südost. Alle liegen an der Zufahrt Süd (Weg/Schotter laut Lageplan). Doppelgarage Nordost an der Straße.
- Wohnung 2 (EG): Küche steht an der Ostwand links vom Flurende, nicht rechts; Raum öffnet sich nach Westen. Fahrt und 360° neu.
- Wohnung 4 (OG): Hinter der Doppeltür liegt Wohnen/Essen, die Küche ist ein eigener Raum. Fahrt (gekürzt) und 360° neu.
- Wohnung 5 (DG): Wohnen hinter der Doppeltür, Essen/Kochen am Westende. Fahrt (gekürzt) und 360° neu.
- Nicht erneut geprüft: Wohnung 3, Nebenräume (Bäder, Kinderzimmer, Schlafen), Balkonfahrten.

## 15.12.2026 nachts: jedes Kapitel einzeln gegen die Pläne geprüft (Marvin)
Alle 52 Kapitel durchgesehen (Übersichten je Gruppe gegen Lageplan, Ansichten, Grundrisse UG1/EG/OG/DG).
- Entfernt: Anflug Nord (x3; zeigte noch Fenster und ein Auto, die es im Plan nicht gibt); Treppenhaus-Kapitel im OG und DG (das Bild zeigt die Haustür und gilt nur fürs EG).
- Gekürzt: Eingang Nord (x4) beginnt nah an der Tür; Fahrt Wohnung 3 ohne den Mittelteil (dort erfand die KI eine Glastür im Wohnraum); Fahrt Wohnung 5 ohne den verkippten Anfang.
- Umbenannt: Wohnung 3 „Zimmer zum Tal“ → „Kind“ (Plan).
- Ohne Befund: Zeitraffer, vier Seitenansichten, Wohnung 1, Wohnung 2, Nebenräume W2–W5 (Fensterlage und Brüstungshöhen laut Grundriss), Balkone/Terrassen.
- Bleibt ungenau (Bild-KI misst nicht): Stufenzahlen (Eingang Nord laut Ansicht fast ebenerdig, im Bild ca. 4 Stufen; Ostläufe ungefähr), Möblierung frei, Belag der Zufahrt (Plan: Weg/Schotter).

## 15.12.2026: Adresse auf onyx-ai.de
- Die Seite ist zusätzlich unter https://onyx-ai.de/objekte/am-hagen-21/ erreichbar (Marvin). Netlify reicht die Adresse auf das Vercel-Projekt durch (`onyx-3d/public/_redirects`, Status 200, noindex in `_headers`). Neuer Stand wird wie bisher über den Vercel-Alias `am-hagen-21.vercel.app` gesetzt und gilt dann für beide Adressen.

## 17.12.2026: letzte Planabweichungen angeglichen (Marvin: „alles so wie auf den Plänen, ohne etwas dazu erfunden“)
- Eingang Wohnung 2 (Nord): laut Ansicht Nord fast ebenerdig (Gelände 252,48, EG 252,80) → 2 Stufen statt ca. 5. Nordansicht neu, Eingang als Standbild (die KI-Fahrt x4 ist raus).
- Zufahrt Süd: laut Lageplan „Weg/Schotter“ → in Süd-, Ost- und Westansicht Schotterweg statt Asphalt.
- Noch abweichend: Im Zeitraffer (Teil 2) erscheint die Zufahrt am Ende noch als befestigte Fahrbahn.

## 25.12.2026: Drehansicht „Haus fertig“ als echte, flüssige 360°-Runde (Marvin)
- Anlass (Marvin): Die bisherige Drehung überblendete nur die vier Standbilder – „Qualität zu schlecht, viel zu langsam“. Gewünscht: das Haus von außen selbst drehen, „so flüssig wie bei der Demo“, aber im echten Aussehen und mit der Originalumgebung. Alles andere auf der Seite bleibt, wie es ist.
- Knopf: heißt jetzt „3D drehen“ (kurz „3D“), vorher „Rundum drehen“.
- Weg: unsichtbares, plangenaues Gerüst (Planstand 23.11.2026: Lageplan, Grundrisse, vier Ansichten, Schnitt) → daraus zwei Kamerarunden mit 1° je Bild (quer 16:9 für `d`, hoch 9:16 für `m`) → Video-zu-Video (Higgsfield seedance_2_6_flash). Die KI bestimmt nur das Aussehen. Kamera und Baukörper kommen aus dem Gerüst und sind Bild für Bild dagegen abgeglichen (Versatz 0 an allen Stichproben); acht Richtungen je Format einzeln angesehen.
- Zweite Fassung: Die erste Runde (Jobs eed0cfff, 6d2281df) hat Marvin abgelehnt – Umgebung zu leer, Kamera zu weit weg, Weg und Treppe an der Ostseite falsch. Danach Gerüst überarbeitet, Test e1587aa3 verworfen (Kugelbäume, gemähter Rasen), Test b0e82e6d bestanden, endgültige Runden 019cf0e3 (quer) und d50e5f89 (hoch).
- Kamera: näher am Haus (quer Füllung 0,82/0,88; hoch 0,9/0,55), Blick ins Tal von Nord und Ost.
- Ostseite laut Plan: ebener Plattenweg vom Eingang neben dem Aufzugsturm an der Wand entlang bis zu fünf Stufen an der Straße, mit Edelstahlgeländer; daneben die Treppe von der Straße bis hinunter zum Stellplatz.
- Balkon Mitte, 2. Reihe von oben (OG): durchgehend mit Glasgeländer wie links daneben (Ansicht Süd). Das frühere Standbild zeigte dort fälschlich ein schmales Fenster.
- Umgebung: dichter, natürlicher Bewuchs wie auf den Standbildern, ungemähte Wiese am Hang. Die zwei großen Tannen, die die Sicht versperrten, fehlen bewusst (Marvin). Doppelgarage im Nordosten nach Lageplan (Marvin: „Garage passt“).
- Bildfolgen: `f/rund360/d` 360 × 1600×900 (26 MB), `f/rund360/m` 360 × 864×1536 (19 MB). Datei 0001 = Südansicht, dann Ost, Nord, West. Naht bei Nordost (Dateien 0135/0136): hoch über 41 Bilder überblendet; quer ohne Überblendung, weil die letzten 41 Bilder des Querclips ein eingefrorenes Standbild waren und verworfen wurden. Dort ändern sich einzelne Büsche von einem Bild zum nächsten leicht.
- Seite: Bilder laden in Stufen (erst jedes 16., dann immer feiner), gezeichnet wird über requestAnimationFrame, nach dem Loslassen dreht das Haus mit Schwung aus. Vorlage, `index.html` und `bau.py` sind angeglichen (`FERTIG`: diese Bildfolge wird nicht aus einem Clip geschnitten). Geprüft am Rechner (1440×900) und am Handy (390×844): keine Fehler, Bild wechselt beim Ziehen, Schwung läuft aus.
- Geschätzt, nicht vermessen: Stufenteilung im mittleren Abschnitt der Außentreppe (im Plan ein geneigter Weg), Fernlandschaft und Lage des Ortes im Tal (nach den Fotos), Straßenhöhen außerhalb des Lageplans, PV-Belegung, Bepflanzung, Autos. Bäume und Büsche sehen aus wie am Ort, sind aber nicht dieselben wie auf den vier Standbildern.
- Bewusst nicht dargestellt (Marvin, 25.12.): die Aufzugstür unten an der Südseite des Turms (Zugang −2. UG, 246,96 laut Lageplan und Ansicht Süd). Der Turm steht in voller Höhe laut Plan.
- Nicht geprüft: echtes iPhone. Auf 390×844 wird das 9:16-Bild seitlich um etwa 9 % je Seite beschnitten.
- Offen: Das Standbild `img/r/haus-sued.webp` im Scrollflug zeigt den Balkon Mitte OG noch als schmales Fenster.

## 27.12.2026: Aufzugseite der Drehansicht nach Vorlagebild (Marvin)
- Anlass (Marvin, mit Bild): „Das ist die richtige Darstellung. Mit dem Aufzugeingang, mit den Treppen und mit dem Stellplatz.“ Betroffen ist nur die Seite mit dem Aufzug; alles andere an der Drehung bleibt, wie es ist.
- Neu an der Ostseite: Stellplatz mit weißer Stützmauer (L-förmig, waagerechte Krone), weiße Aufzugstür am Fuß des Turms (Südseite), eine gerade Treppe vom Stellplatz bis zur Straße in fünf Läufen (27 Steigungen, ohne Geländer) mit weißer Wange zur Hausseite, geschnittene Hecken. Der Steg vom Eingang neben dem Turm bis zu den fünf Stufen an der Straße bleibt. Es gibt einen Aufzugsturm (den dunklen an der Ostwand).
- Ersetzt für die Drehansicht die Festlegungen vom 10.12. („Eine Treppe vom Stellplatz hinauf zur Straße gibt es nicht“), vom 15.12. („Keine Treppe an der Fassade“) und vom 25.12. („Bewusst nicht dargestellt: die Aufzugstür“).
- Weg: Gerüst an der Ostseite umgebaut, beide Runden neu erzeugt (Jobs e8368578 quer, ce6d4d20 hoch) und daraus nur die Ostseite in die bestehenden Bilder eingesetzt: Zone als Maske aus dem Gerüst mit weichem Auslauf in der Wiese, Bildversatz je Bild gemessen, Farbe an den weißen Hauswänden angeglichen. Außerhalb der Zone stammen die Bilder aus denselben Quellbildern wie am 25.12.
- Geschätzt, nicht aus dem Plan: Teilung der Treppe in Läufe und Podeste, Wange mit Rasenstreifen zwischen Treppe und Steg, untere Hecke (aus dem Vorlagebild).
- Bekannt: In der Querfassung ist der Rasen neben der Treppe etwas grüner als die Wiese, mit weichem Übergang (Marvin: Rasenfarbe ist egal). Jedes vierte Bild wechselt in der Zone etwas stärker als die übrigen (kommt aus dem erzeugten Video).
- Bildfolgen: `f/rund360/d` 360 × 1600×900 (25 MB), `f/rund360/m` 360 × 864×1536 (19 MB). Seite sonst unverändert, nur der Wert `v` der Bildfolge ist neu.

## 28.12.2026 – Wände W2/W3 (Hinweis Ali)
Abgleich mit Plan Erdgeschoss (4003):
- **W2:** Hinter der Haustür liegt der geschlossene Windfang (5,38 m²), Tür rechts in den Flur. Der Clip x5 zeigte hinter der Tür einen langen Flur bis ins Wohnen. Jetzt: x5 endet an der Haustür (Schnitt 0–2,2 s), danach neues Standbild `w2-windfang`.
- **W3:** Der Flur (13,80 m²) ist geschlossen: rechts Tür Schlafen, am Ende WC, Gang nach rechts zum Wohnen. Der Clip w3-tuer zeigte den Wohnraum offen am Flur. Jetzt: Standbild `w3-flur` (ersetzt das alte, ungenutzte Bild gleichen Namens), w3-tuer entfernt.
- Flur W3 danach nachgebessert (Marvin: keine erfundenen Türen): links Tür Bad, Einbaunische, Tür Kind – wie im Plan.
- **W2 Wohnbereich** (Marvin: „Wohnung 2 genau wie auf dem Plan“): Im Plan ist die Südfront durchgehend verglast (Schiebeelemente 5,58 m und 5,60 m, dazwischen ein Pfeiler). Die Fahrt w2-tuer zeigte dort ein Wandstück mit Bild. Jetzt: w2-tuer endet im Flur (0–2,4 s), der Wohnraum folgt als Standbild `w2-wohnen-plan`. Die Drehansicht „Wohnung 2“ ist herausgenommen, weil sie noch das Wandstück zeigt.
- Geprüft und unverändert: Flur W2 (links Tür Windfang, rechts Bad und Kind), Schlafen, Elternbad, Kind, Bad, Balkon; W3 Wohnen/Kochen, Kind, Schlafen, Bad.

### 28.12. zweiter Durchgang – jeder Raum W2/W3 gegen den Planausschnitt (Marvin: „ganz genau, nichts erfinden, alles logisch“)
- **Bad W2:** Laut Plan Waschtisch und WC an der Westwand, Fenster in der westlichen Hälfte der Nordwand, Dusche in der Nordostecke. Vorher WC und Dusche vertauscht, Fenster rechts. Neu.
- **Bad W3:** Laut Plan Doppelwaschtisch, WC und Dusche an der Ostwand, ein bodentiefes Fenster nach Süden. Vorher WC/Dusche an der Westwand, Spiegel wirkte wie ein zweites Fenster. Neu.
- **Wohnen/Kochen W3:** Nordfenster laut Plan in der westlichen Wandhälfte, vorher über dem Esstisch. Neu als Standbild (Fahrt w3-lang entfällt). Drehansicht „Wohnung 3“ herausgenommen.
- **Schlafen W2 und W3:** dunkle Fensterrahmen wie im übrigen Haus (vorher weiß). W2: Bett an der Nordwand links vom Fenster wie im Plan. Beide als Standbild.
- Ohne Befund: W2 Flur, Kind, Elternbad (WC/Waschtisch West, Tür Ost, Fenster Nord), Balkon; W3 Kind (Schiebetür nur im westlichen Teil der Südwand), Balkon, Treppenhaus.
- Nicht gezeigt (kein Bild, also nichts erfunden): W2 Gäste-WC und Abstellraum; W3 WC und Abstellraum.
- Offen: Möbel stehen nicht überall wie im Plan eingezeichnet (z. B. W3 Kind: Bett/Schreibtisch). Maße nicht zentimetergenau.
- Innentüren vereinheitlicht (weiß, schwarzer Griff wie im Flur): Elternbad W2, Kind W2, Kind W3.

### 28.12. abends – Fahrten in W2/W3 wieder da (Marvin: Seite ist Referenz, man soll durchlaufen können)
Regel: Jede Fahrt startet auf einem plangeprüften Bild und zeigt nur, was dort schon zu sehen ist (langsame Fahrt nach vorn), oder hat plangeprüftes Start- UND Endbild. Jede Fahrt wurde Bild für Bild geprüft.
- W2: Haustür (x5) → Windfang mit Tür rechts in den Flur (0–5,6 s) → Flur mit korrigierter Glasfront im Hintergrund (0–2,7 s; der Rest der KI-Fahrt zeigte eine erfundene Glaswand und ist abgeschnitten) → Wohnen (Fahrt auf die Glasfront zu) → Balkon → Schlafen (Fahrt).
- W3: Flur (Fahrt) → Wohnen/Kochen (Fahrt) → Kind → Balkon → Schlafen (Fahrt) → Bad.
- Bäder und Kinderzimmer bleiben Standbilder mit langsamer Zufahrt (wie in W1/W4/W5). Drehansichten W2/W3 weiterhin herausgenommen.

## 28.12.2026 nachts – W1, W4, W5 Raum für Raum gegen die Pläne (UG1 4002, OG 4004, DG 4005)
**Wohnung 1**
- Kochen/Essen/Wohnen neu: Insel vorn, Küchenzeile mit Backöfen an der Nordwand, Tür zum Flur, Esstisch, 4,90 m breite Öffnung zum Wohnen, Schiebetür West zur Terrasse. Vorher Reihenfolge falsch und ein erfundener Holzpfeiler. Die alte Fahrt endet im Flur (0–4,0 s), danach neue Fahrt.
- Elternbad: WC an der Westwand vor dem Waschtisch, Dusche am Südende. Bad: Wanne, Doppelwaschtisch, WC alle an der Ostwand; Tür rechts.
- Schlafen: Türen weiß wie im Flur. Drehansicht „Wohnung 1“ herausgenommen (alter Wohnbereich).
**Wohnung 4**
- Bad 2: Doppelwaschtisch, WC, Dusche an der Ostwand. Schlafen: Fahrt gespiegelt, damit Fenster (Nord) und Bett (Westwand) wie im Plan liegen. Fahrt ins Wohnen beginnt später (0,9 s), der Anfang zeigte eine erfundene Theke im Flur.
**Wohnung 5**
- Schlafen: erfundener offener Durchgang zur Ankleide entfernt (Ankleide hat laut Plan eine eigene Tür vom Gang). Elternbad: Doppelwaschtisch und WC an der Südwand, Dusche am Ostende vor dem Fenster. Bad: Dusche hinten links, Fenster in der rechten Wandhälfte.
**Ohne Befund:** W1 Flur, Kind 1, Kind 2; W4 Wohnen/Essen, Elternbad, Arbeiten, Kind 1–3; W5 Wohnen/Essen, Kind 1, Kind 2, Arbeiten; Drehansichten W4 und W5.
**Offen:** W1 Flur: Durchgang zum Kochen ohne Türblatt (Plan: Tür 88,5). Terrasse W1 und Balkon W4: runde Stützen, Plan zeigt quadratische; W1 zwei statt einer. Möbel stehen in den Kinderzimmern nicht überall wie eingezeichnet. Nicht gezeigt: Ankleiden, Abstellräume, Gäste-WCs, Speisekammern.

### 28.12. spät – Außen: Standbild Ost herausgenommen
Marvin: Die Aufzugseite der Drehansicht (Aufzugstür, Treppe, Stellplatz – Freigabe 27.12.) stimmt. Das Standbild `haus-ost` zeigte diese Seite noch nach dem Stand vom 17.12. (ohne Aufzugstür, andere Treppe) und widersprach damit der Drehansicht. Marvin: „Zeige lieber weniger, dafür das, was wichtig ist, und erfinde nichts dazu.“ → Kapitel `haus-ost` entfernt, kein neues Bild erzeugt. Das Bild liegt weiter in `img/r`.
Noch unterschiedlich zwischen Standbildern und Drehansicht (nicht geändert): Umgebung (Standbilder: Hang und Bewuchs nach den Fotos; Drehansicht: offene Wiese mit Einzelbäumen), Dach von Osten, Balkon Mitte OG im Standbild Süd.

### 28.12. spät – Außen ohne Abweichungen (Marvin: „Es soll keine Abweichungen geben.“)
- Die vier Außen-Standbilder im Scrollflug sind jetzt Einzelbilder der freigegebenen Drehansicht: `img/r/aussen-sued|ost|nord|west.webp` = `f/rund360/d/0001|0091|0181|0271.webp`. Nichts neu erzeugt. Kapitel `haus-ost` ist damit wieder drin (Aufzugseite wie freigegeben).
- Die alten Standbilder `haus-sued|ost|nord|west.webp` (Stand 17.12.) liegen weiter in `img/r`, werden aber nicht mehr gezeigt.
- Nahbild `eingang-nord` herausgenommen (zeigte die Nordseite anders als die Drehansicht).
- Belag der Zufahrt ist laut Marvin egal.
- Weiter unterschiedlich und nicht geändert: Der Zeitraffer (Kapitel aufbau01/aufbau2) steht auf dem Originalfoto vom Grundstück und endet mit dem Haus in der echten Umgebung; die Drehansicht zeigt eine nachgebaute Umgebung. `ost-eingang` (Originalfoto von Ali mit Aufzug) zeigt die echte Umgebung.
- Zeitraffer Teil 2 gekürzt (0–3,0 s): endet am Rohbau mit eingesetzten Fenstern. Das verputzte Haus am Ende wich leicht von der Drehansicht ab (Marvin: „Zeitraffer-Ende kürzen“). Der volle Clip liegt weiter in `flug/clips/aufbau2.mp4`.
- Zeitraffer geglättet (Marvin: „Warum flimmert das?“ – nur ohne Credits): Der Himmel sprang von Bild zu Bild in der Helligkeit. Beide Clips vor dem Zerlegen lokal zeitlich gemittelt und entflackert (ffmpeg `tmix=frames=7` + `deflicker`), keine KI. Gemessene Unruhe im Himmel Teil 1: 2,43 → 1,50. Originale: `flug/clips/aufbau01.alt10.mp4`, `aufbau2.alt10.mp4`.

### 28.12. spät – Drohnenflug ums Haus und Umschauen in W1–W3 (Marvin), beides ohne KI und ohne Credits
- **Kapitel „Einmal ums Haus“ (`hausflug`)** nach dem Zeitraffer: jedes dritte Bild der freigegebenen Drehansicht `f/rund360` (121 Bilder, Start und Ende Süd, über Ost, Nord, West). Quer aus `d`, hoch aus `m` (Ausschnitt 4:5). Die Bilder liegen fertig in `f/hausflug` (`FERTIG_KAP` in bau.py).
- **Umschauen in Wohnung 1, 2 und 3** (Knopf „3D drehen“ → Wohnung wählen): Der Blick schwenkt im plangeprüften Weitwinkelbild des Wohnbereichs nach links und rechts (61 Ausschnitte, Start in der Mitte, an den Enden Anschlag). `f/w1-blick`, `f/w2-blick`, `f/w3-blick`. Das ist kein 360°-Rundblick wie in W4/W5, sondern etwa der Bildwinkel des Weitwinkelbildes; dafür ist nichts dazuerfunden.

## 28.12.2026 abends: Flimmern, Rundflug am Handy, Umschauen in jedem Raum (Marvin)
- **Flimmern:** Ursache war die Überblendung zwischen zwei Bildern über den ganzen Abstand. Bei bewegter Kamera gibt das Doppelkonturen, die beim Scrollen pulsieren. Jetzt: Überblendung nur noch im mittleren Teil des Abstands (30–70 %), sonst steht das scharfe Bild. Zeitraffer (stehende Kamera) blendet weiter weich über den ganzen Abstand (`SANFT`).
- **Rundflug `hausflug`:** alle 360 Bilder der Drehansicht statt jedes dritten (1° je Bild, 361 Dateien, Start und Ende Süd), ohne Überblendung, immer das nächstliegende Bild (`VOLL`). Am Handy bildfüllend im Hochformat (720×1280 aus `f/rund360/m`) wie die Drehansicht, nicht mehr als 4:5-Ausschnitt. Marvin: „nur die Aussicht und das Gebäude, nicht zu nah“. Tempo 0,235, Scrollweg wie vorher.
- **Zeitraffer:** Clips aus den Originalen (`*.alt10.mp4`) stärker geglättet (ffmpeg `tmix` 13 Bilder dreieckig, `deflicker` 11). Unruhe 1,89 → 0,36 (Teil 1) und 1,49 → 0,33 (Teil 2); Stand davor 0,46/0,44 (`*.alt11.mp4`). Bildrate bleibt 7/s; `frames2.sh` nimmt als 4. Wert eine andere Bildrate (`FPS` in bau.py).
- **Umschauen:** Knopf „Hier umschauen“ im Bild in jedem Wohnungskapitel. In einem Raum mit Standbild öffnet er genau dieses Bild zum Schwenken nach links und rechts (am Handy füllt das Bild die Höhe, am Rechner 1,35-fach). In Kapiteln mit Fahrt öffnet er die Umschau der Wohnung. Der Knopf in der Leiste heißt in Wohnungen „Umschauen“. Nichts neu erzeugt, keine Credits.
- Grenze: kein Blick nach hinten. Eine volle Drehung je Raum bräuchte neu erzeugte Rundumbilder, die Wand hinter der Kamera müsste Raum für Raum gegen den Plan geprüft werden.
- Geprüft lokal am Rechner (1470×800) und iPhone 13: 52 Kapitel, keine Fehler, Knopf in Raum und Fahrt sichtbar, Schwenken verschiebt das Bild.

## 28.12.2026 nachts: Außenstellplatz West und Außentreppe – noch NICHT in der Seite (offen)
- Marvin: „Bau den Stellplatz links außen ein … so wie auf der rechten Seite, nur links. Und die Treppen hoch. So wie auf dem Plan.“
- Plan: Grundriss −2. UG (4001), Ansicht Süd (4021) und Lageplan (4000/1) zeigen westlich der Außentreppe einen Stellplatz 2,5 × 5,0 m im Freien; daneben die Treppe mit 19 Stufen zwischen Stellplatz und Wand Stellplatz 1. Ali hatte ihn am 09.12. schon bestätigt („2 Außenstellplätze fehlten“). Die Drehansicht vom 25./27.12. zeigt ihn nicht, dort ist Wiese; die Treppe fehlt ebenfalls (nur die weiße Stufenwand).
- Die Doppelgarage oben am Weg steht im Lageplan als Neubau („Doppelgarage OK Attika=257.05“, Flurstück 757). Sie ist nicht erfunden.
- Versuch 1 (lokal, ohne KI): Kamerabahn der Querfassung aus den 360 Bildern rekonstruiert (alle Bilder, mittlerer Fehler 0,68 Pixel), Maßstab über die Gebäudehöhe 15,12 m, Stellplatz/Mauer/Treppe als Flächen eingezeichnet. Ergebnis: Lage stimmt von Süden, sieht aber eingeklebt aus; von Norden und Westen schwebt es über dem Hang, das gezeichnete Auto wirkt künstlich. Nicht eingebaut.
- Versuch 2 (Higgsfield seedance_2_6_flash, video_edit, Job afc53bb3): Die KI hat den Platzhalter in vielen Bildern ignoriert und anderes verändert (Auto beim Aufzug fehlt). Nicht verwendbar.
- Richtiger Weg: wie am 27.12. die Aufzugseite – Gerüst an der Westecke ergänzen, beide Runden neu erzeugen und nur die Zone einsetzen. Das Gerüst liegt im Chat, der die Drehansicht gebaut hat.
- Maße für das Gerüst (örtliches System: Ursprung = Südende der weißen Stufenwand am Boden, x entlang der Fassade des Westflügels nach Ost, y nach Nord, z hoch; Hof = 0): Stellplatz x −2,75…−0,10, y −0,8…4,2; Zufahrtsfläche davor bis zum Weg (y −4,4); Treppe x 0,42…1,72, y ab 0,15, 19 Stufen 15,3 × 28 cm; Pfosten der Terrasse bei x 2,09, y −0,61. Skripte und Rahmen: `docs/objekte/am-hagen-21-flug/stellplatz-west/`.

## 28.12.2026 nachts: Außenstellplatz West als Standbild im Kapitel „Südseite“ (Marvin)
- Marvin: „Lass den Stellplatz einfach aus der Drehansicht. Hauptsache, man kann ihn sehen. Irgendwo.“ – „Spiegel einfach den rechten Stellplatz genauso auf den linken.“ Fassung von Marvin freigegeben („lass es so“, „Gut“).
- Kapitel `haus-sued` zeigt jetzt `img/r/aussen-sued-stell.webp`: Südansicht mit Außenstellplatz West (Pflaster, weiße Stützmauer außen, Auto) und der Außentreppe zwischen Stellplatz und Terrassenpfosten, wie Plan 4001 und Ansicht Süd. Am Handy liegt der Ausschnitt links (`FOKUS` 0,01), damit Stellplatz und Treppe zu sehen sind.
- Weg: Bild 352 der Drehansicht, Lage von Stellplatz, Mauer und Treppe aus der rekonstruierten Kamerabahn eingezeichnet, dann als Einzelbild nachgezeichnet (Higgsfield gpt_image_2_5, Job 65443a6d; zweite Fassung e82390a1 nicht verwendet). Außerhalb der Ecke nur Kantenunterschiede zur Vorlage, keine Änderung am Baukörper.
- Geschätzt, nicht vermessen: Höhe und Verlauf der Stützmauer, sichtbare Stufenzahl der Treppe, Auto.
- Bewusst unterschiedlich: Drehansicht „Haus fertig“ und Kapitel „Einmal ums Haus“ zeigen an der Westecke weiter Wiese ohne Stellplatz und Treppe. Das alte Bild `aussen-sued.webp` liegt weiter in `img/r`.

## 29.12.2026: Wohnung 5 mit eigener Einrichtung (Marvin)
- Anlass (Marvin): Beim Drehen sahen Wohnung 4 und Wohnung 5 gleich aus. Es waren zwei verschiedene Bildfolgen, aber mit fast denselben Möbeln (helles Sofa, Juteteppich, Travertintisch, helles Sideboard).
- Wohnung 5 Wohnen/Essen/Kochen neu eingerichtet: Sofa anthrazit, Teppich grau, Couchtisch und Sideboard in dunklem Nussbaum, Sessel schwarzes Leder, Esstisch dunkel mit schwarzen Stühlen, Küche dunkles Holz. Wände, Decke, Boden, Türen, Glasfronten, Terrasse und Aussicht unverändert (Bild neben Bild mit den geprüften Ausgangsbildern verglichen).
- Bilder (gpt_image_2_5, nur Einrichtung ausgetauscht): Blick nach vorn b5ea41f3 (aus 5b69d0a2), Blick zurück f9419b7c (aus 61b03158).
- Drehansicht `w5-rund`: Schwenk zwischen diesen beiden Bildern über die Glasfront (minimax_h3, Job 31cff6e7, 0–8,2 s), hin und lokal rückwärts zurück (164 Bilder). Die Nordwand wird wie bisher nicht gezeigt.
- Kapitel `w5-tuer`: neue langsame Fahrt nach vorn aus dem neuen Bild (Job e6fe94cc, 0–4,5 s). Kapitel `w5c` (Dachterrasse) beginnt 2,0 s später, damit der alte Esstisch nicht mehr im Bild ist.
- Unverändert: alle anderen Räume der Wohnung 5 (helles Holz in Schlafen, Bädern, Kinderzimmern) und die Terrassenmöbel.
- Alte Clips: `flug/clips/w5-rund.alt12.mp4`, `w5-tuer.alt12.mp4`. Higgsfield: 36,5 Credits (268,1 → 231,6).

## 30.12.2026: Neuer Ablauf mit begehbaren Wohnungen (Marvin) – Branch claude/am-hagen-21-begehung
- Ablauf: Zeitraffer → Flug ums Haus und vier Außenbilder → „Haus drehen“ → Wohnung wählen und selbst begehen (ersetzt die Fahrten und Bilder in den Wohnungen).
- `index.html` = neuer Ablauf, erzeugt aus `scroll.html` mit `docs/objekte/am-hagen-21-flug/bau_begehung.py scroll.html index.html`. `scroll.html` = bisherige Seite, unverändert.
- Begehbare Wohnungen (gebaut vom Hauptchat): `wohnungen/w1` bis `w5`, laufen in einem Rahmen; Zurück-Knopf oder Esc führt zur Auswahl.
- Prüfung 30.12.: Wände, Fenster, Türen und Räume aller fünf Wohnungen gegen die Pläne 4002–4005 (Stand 23.11.2026) verglichen, Außenteile gegen die Ansichten; ganze Seite an Laptop und iPhone 13 ohne Fehler.
- Sicherung der bisherigen Fassung: Branch `sicherung/am-hagen-21-alte-version` (14aac4c).
- Marvin: live schalten, wenn alles korrigiert und geprüft ist. Gefällt es Ali nicht: Adresse am-hagen-21.vercel.app wieder auf das Deployment von Commit 14aac4c legen (dpl_2zBkmWXSkmpsUza6D7zevncwyAAu).

## 31.12.2026: Echte 3D-Möbel, Look wie im Drohnenflug und Bodenwechsel in allen fünf Wohnungen (Marvin)
- Möbel (Sofa, Sessel, Stühle, Tische, Hocker, Betten, Nachttische, Schreibtische) sind jetzt KI-erzeugte 3D-Objekte nach eigenen Einzelbildern. Wohnzimmer gestellt wie im Drohnenflug. Boden Eiche, Küchen in Eiche mit Travertin, Wohnung 5 grau mit Nussbaum.
- Licht neu gerechnet, tiefe Sonne, weicher Glanz auf Boden, Stein und Holz. Abschalten zum Vergleichen: `?matt`.
- Neuer Knopf „Boden“: Eiche hell, Eiche dunkel, Fliese hell, Fliese dunkel, mit Hinweis „Beispiel, unverbindlich“. Bilder in `wohnungen/boden/`. Bäder und Balkone bleiben gleich.
- Behoben: Spalten neben Brüstungen und Fensterrahmen, Flecken auf Wänden und Vorhängen, treppige Kanten der schrägen Wände (höchstens 4,5 cm begradigt), Überbelichtung im Kinderzimmer W3, Pflanzen in Möbeln (W4, W5), Vase auf dem Kochfeld (W5), lose Beine der Sonnenliegen, versetzte Wandbilder, Kante unter dem Talfoto.
- Raumaufteilung, Türen und Fenster unverändert. Geprüft: jeder Raum in vier Richtungen, jede Wohnung in der ganzen Seite am Rechner und als iPhone 13 (gehen, Boden wechseln), keine Fehler.
- Sicherung der Fassung davor: Branch `sicherung/am-hagen-21-vor-3d-moebel` (34cd712), Deployment dpl_DEGhr2SV46H1fiAXTz89uzqrGWjx. Zurück: Adresse am-hagen-21.vercel.app wieder auf dieses Deployment legen.
