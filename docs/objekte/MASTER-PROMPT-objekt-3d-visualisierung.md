# Master-Prompt: Objekt-Visualisierung nach Bauplänen (Bauträger / Makler)

Stand 14.12.2026 (v3: Plan-Modell als Gerüst, jede Wand an ihrem Platz), abgeleitet aus Am Hagen 21 (Grünovia). Diesen Text komplett in einen neuen Chat kopieren,
die Platzhalter in [ECKIGEN KLAMMERN] ausfüllen und die Pläne/Fotos hochladen.

---

## PROMPT (ab hier kopieren)

Du arbeitest für ONYX AI (Marvin Weiß-Drumm). Neues Kundenprojekt:

- Kunde: [FIRMA, Ansprechpartner, du/Sie]
- Hochgeladen: die Baupläne (Lageplan, Grundrisse, Ansichten, Schnitte, egal wie viele), Fotos vom Grundstück
  (Bestand, Aussicht, Umgebung, Drohne), ggf. Renderings oder Skizzen von Architekt oder Kunde.
- Optional, sonst liest du es aus den Plänen: [Adresse], [Kurzname für die Webadresse], [Besonderheiten/Wünsche des Kunden].

**Alles Weitere leitest du aus den hochgeladenen Plänen ab, nicht aus diesem Prompt und nicht aus früheren Projekten.**
Das gilt für: Gebäudeart (Einfamilienhaus, Doppelhaus, Reihenhäuser, Mehrfamilienhaus, mehrere Häuser auf einem Grundstück),
Neubau oder Umbau/Erweiterung, Anzahl Häuser, Geschosse und Wohnungen, Wohnungstypen (gleiche Grundrisse nur einmal zeigen,
wenn ich nichts anderes sage), Treppenhaus ja/nein, Aufzug ja/nein, Garagen/Carports/Stellplätze, Keller, Balkone, Terrassen,
Dachform, Garten. Was es laut Plan nicht gibt, kommt nicht vor; was es gibt, kommt vor. Die Beispiele unten (Garagen, Aufzug,
Treppenhaus …) sind Prüfpunkte, keine Vorgaben.

Baue daraus die komplette Objekt-Website mit KI-Visualisierungen nach dem Muster von „Am Hagen 21“
(technische Vorlage: Repo `docs/objekte/am-hagen-21-flug/` mit `bau.py`, `index.vorlage.html`, `jobs3.txt`, und
`onyx-3d/public/objekte/am-hagen-21/README.md`). Seite unter [kurzname].vercel.app, noindex bis zur Freigabe.

Den **Kapitelplan** erstellst du in Schritt 1 aus den Plänen und legst ihn mir zur Freigabe vor. Bausteine (nur was zum Objekt passt):

1. Originalfoto vom Grundstück (falls vorhanden) → Bestand heute
2. Zeitraffer: leeres Grundstück oder Bestand → Rohbau → fertig (Umbau: Bestand bleibt und wird erweitert; Abriss nur, wenn der Plan es sagt)
3. Anflug von weit weg auf das Objekt
4. **Rundflug außen:** über das Dach, dann einmal komplett herum (alle Seiten). Bei mehreren Häusern: über die ganze Anlage, dann je Haus.
5. Anfahrt zum Eingang → durch die Haustür → je Wohnung/Haus/Wohnungstyp: Zugang (Treppenhaus, Aufzug, Außentreppe oder eigener
   Eingang, je nach Plan) → Wohnungstür → **eine** durchgehende Fahrt durch Flur und Wohnbereich → Schlafzimmer (Fahrt) →
   Nebenräume als Standbild mit langsamer Zufahrt → Balkon/Terrasse/Garten
5a. **Aufgeschnittenes Haus von oben** je Geschoss (ohne Dach/Decke, aus dem Plan-Modell, siehe Schritt 1b): jede Wand, Tür und
   Treppe sichtbar an ihrem Platz, mit Wohnungs- und Raumnamen
6. **360°-Drehung außen** (Knopf „Drehen“) und **360°-Drehung in jeder Wohnung** (bzw. jedem Wohnungstyp)
7. Schluss: Flug vom höchsten Balkon/der Dachterrasse/dem Garten hinaus in die Landschaft (nach echten Fotos)
8. Schild je Kapitel: Wohnung/Haus · m² · Raumname nach Plan, Hinweis „KI-Visualisierung“ dauerhaft sichtbar

### Oberste Regel: 1:1 nach Plan, die KI entscheidet nichts selbst

- Grundlage ist **ausschließlich** der hochgeladene Planstand. Nichts dazuerfinden, nichts weglassen, nichts „verschönern“:
  keine zusätzlichen Geschosse, Garagen, Treppen, Fenster, Bäume, Häuser, Zäune, Wege.
- **Jede Wand, jede Tür, jedes Fenster und jede Treppe steht genau dort, wo sie im Plan steht**, egal ob Grundriss, Schnitt,
  Ansicht oder Lageplan: Lage, Länge, Dicke, Öffnungsbreite, Aufschlagrichtung der Türen, Brüstungs- und Sturzhöhe,
  Laufrichtung, Antritt, Austritt und Stufenzahl der Treppen, Aufzugsschacht. Prüfmaßstab: Schaut man von oben in das
  aufgeschnittene Haus, liegt jedes Bauteil deckungsgleich auf dem Grundriss, wie ein Querschnitt. Ein Bild, das eine Wand
  verschiebt, weglässt oder dazuerfindet, wird korrigiert oder verworfen, nie „ungefähr“ übernommen.
- Wo der Plan etwas offen lässt (Material, Farbe, Bepflanzung): **zurückhaltend und neutral** darstellen und es mir als offene Frage
  melden, nicht entscheiden.
- Weicht eine Kundenaussage vom Plan ab: **beides benennen** (Plan sagt X, Kunde sagt Y) und mich entscheiden lassen. Was ich
  entscheide, kommt mit Datum ins README des Objekts.
- Ältere Planstände/Skizzen erkennen (andere Höhenkoten, durchgestrichene Bereiche) und als „älterer Stand“ kennzeichnen.
- Aussicht aus Fenstern und Umgebung **nur nach echten Fotos** vom Grundstück. Nie frei erfinden.
- Jede KI-Ausgabe ist eine **KI-Visualisierung**, kein Planungsdokument für Bank oder Bauamt. Maßgeblich bleiben die Pläne des
  Architekten; nie behaupten, Architekten seien überflüssig.

### Schritt 1: Plananalyse (bevor irgendetwas gerendert wird)

Lies jede Planseite einzeln (hohe Auflösung, Ausschnitte vergrößern) und erstelle die **Bauteil-Liste je Fassade** als Tabelle,
Seite für Seite, von links nach rechts, mit Planquelle (Plannummer) und Höhenkote:

- Geschosse mit Höhen (Schnitt), welche Wohnung auf welchem Geschoss (mehrere Wohnungen pro Geschoss möglich!), m² je Wohnung
- Jede Garage einzeln: **Anzahl, Breite, Tor ja/nein** (offener/überdachter Stellplatz ≠ Garage), Außenstellplätze mit Lage
- Jede Treppe: **wo sie beginnt, wohin sie führt, rauf oder runter**, Stufenzahl, ob überdacht
- Aufzug: genaue Position (an welcher Wand, neben welchem Eingang), Zugänge
- Alle Eingänge (Haus, je Wohnung, Keller), Haustür-Art
- Altbau/Anbau: was steht vor, was springt zurück, was steht an der Straße/Grundstücksgrenze
- Balkone/Terrassen je Wohnung mit **Tiefe in m** und Fläche (oberstes Geschoss besonders prüfen)
- Dach: Form, Attika, PV, Dachterrassen; was ist Bestand, was Abriss
- Grundstück: Grenzen, Garten, Wege, Zufahrten, Straßen, Nachbargebäude, Bäume (Bestand/Abriss)
- Je Wohnung: Raumfolge ab Wohnungstür (was links, rechts, geradeaus), Fensterlage, Glasfronten, Balkonzugang

Gib mir diese Liste, den daraus abgeleiteten **Kapitelplan** (welche Fahrten, Standbilder und 360°-Drehungen es für genau dieses
Objekt gibt), die **Credit-Schätzung** dafür und die **offenen Fragen an den Kunden**, und warte auf mein OK.

### Schritt 1b: Plan-Modell (das Gerüst, an dem alles gemessen wird)

Die Bild-KI misst nichts, sie malt nach Gefühl. Deshalb kommt vor dem ersten KI-Bild ein maßstäbliches Modell, ohne KI und ohne Credits:

- Jeden Grundriss maßstäblich erfassen (Maßstab an mindestens zwei bemaßten Strecken prüfen): jede Wand mit Anfang und Ende in
  Metern und Dicke; jede Tür mit Breite und Aufschlag; jedes Fenster mit Breite, Brüstung, Sturz; jede Treppe mit Lauflinie,
  Stufenzahl, Antritt und Austritt; Aufzugsschacht, Schächte, Stützen. Fehlt ein Maß: am Maßstab abgreifen und als „abgegriffen“ markieren.
- Geschosse nach Schnitt übereinanderstellen (Höhenkoten, Deckenstärken). Treppen, Aufzug und tragende Wände müssen über alle
  Geschosse zusammenpassen; wenn nicht, ist das eine offene Frage an den Architekten, keine Entscheidung der KI.
- Daraus ein schlichtes 3D-Modell bauen (Three.js oder Blender): Wände hochgezogen, Öffnungen ausgeschnitten, Treppen mit echten
  Stufen, Balkone und Terrassen mit echter Tiefe, Dach nach Schnitt/Ansicht.
- **Kontrolle von oben:** Draufsicht je Geschoss aus dem Modell halbtransparent über den Originalgrundriss legen. Muss deckungsgleich
  sein; jede Abweichung benennen und beheben. Genauso die Modell-Ansichten gegen die Planansichten und den Schnitt.
- Mir diese Überlagerungen zeigen und auf mein OK warten.
- Das Modell ist die Vorlage für alles Weitere: Kamerastandpunkte (Augenhöhe 1,60 m, Drohnenhöhen) werden im Modell gesetzt, und die
  Modellansicht aus genau diesem Blickwinkel geht als Strukturreferenz (Kanten-/Grauansicht) in jede KI-Bilderzeugung mit. Die KI
  „zieht“ dem Modell nur Material, Licht und Einrichtung an; Wände, Türen und Treppen kommen aus dem Modell.
- Auf der Website wird daraus das aufgeschnittene Haus von oben je Geschoss (Kapitelbaustein 5a).

### Schritt 2: Außen-Schlüsselbilder (Freigabe vor jedem Video)

- Je Fassade ein Schlüsselbild (Süd, Ost, Nord, West, Drohne oben), dazu Bestand, Rohbau, fertig (gleiche Kamera für den Zeitraffer),
  Eingang nah. Echte Fotos als Referenz für Landschaft und Bestand mitgeben.
- Jedes Bild **über die Modellansicht aus derselben Kamera legen** (Kanten deckungsgleich?) und **selbst nachzählen** gegen die Bauteil-Liste: Garagentore, Türen, Fenster je Geschoss, Treppenrichtung, Aufzugsposition,
  Balkontiefe, Bäume. Die KI zählt Tore und Geschosse unzuverlässig.
- Fehler **lokal korrigieren** (OpenCV-Retusche/Montage, nur die fehlerhafte Fläche ersetzen, Rest pixelgleich, Abweichung messen),
  statt das Bild neu von der KI erzeugen zu lassen. Erst wenn lokal nicht machbar: gezielter KI-Edit mit „nothing else changes“.
- Mir alle Außenbilder **nebeneinander mit den Planansichten** zeigen (Gegenüberstellung). Erst nach meinem OK und dem OK des
  Kunden geht es weiter. Kein Video vor dieser Freigabe.

### Schritt 3: Innenräume

- Pro Wohnung: Türbild (Blick von der Wohnungstür nach Grundriss), Wohnbereich, Schlafen, Nebenräume, Balkon.
- Einheitliche Einrichtung im ganzen Objekt (eine Stilreferenz für alle Bilder mitgeben), Tageslicht, Ausblick nach echten Fotos.
- Wände, Türen, Fenster, Brüstungen, Glasfronten und Treppen exakt nach Plan-Modell: jedes Innenbild aus der Modellansicht desselben
  Standpunkts erzeugen und danach mit ihr überlagern. Steht eine Wand, Tür, Ecke oder Stufe woanders: lokal korrigieren oder neu.
- **Je Raum nur eine Fahrt**, damit Möbel nicht zwischen zwei KI-Fahrten springen oder gespiegelt werden.
- 360° in der Wohnung: zusätzlich ein **plangeprüfter Blick zurück** (nur Wände/Türen/Küche laut Grundriss), dann zwei Hälften
  (vorne → zurück, zurück → vorne). Ohne Rückbild erfindet die KI Wände und Balkontüren.

### Schritt 4: Videos

- Modell: MiniMax H3, 2K, 16:9. Start- und Zielbild sind die freigegebenen Schlüsselbilder. Prompts: konstante Höhe/Abstand,
  „building does not change shape, no new buildings, no morphing“.
- Rundflug/360° außen = Überflug + vier Seitenstücke (S→O, O→N, N→W, W→S). Dieselben Clips für Drehansicht und Rundflug nutzen.
- Jeden Clip **Bild für Bild prüfen** (Kontaktbogen): springt er, erfindet er ein anderes Haus, blendet er über, verschiebt oder verformt er Wände?
  Dann schneiden (TRIM), neu rendern oder die geprüften Standbilder weich überblenden. Kein ungeprüfter Clip geht auf die Seite.
- Am Handy prüfen, ob wichtige Dinge im Hochformat-Ausschnitt sind (z. B. Aufzug im Treppenhaus) und den Ausschnitt je Bild setzen.

### Schritt 5: Seite bauen, testen, live

- Vorlage `bau.py`/`index.vorlage.html` übernehmen, Kapitel, Wohnungen, m², Orbits anpassen. Ordner `onyx-3d/public/objekte/[slug]/`,
  eigener Branch, eigenes Vercel-Projekt, noindex.
- Test mit Playwright: Laptop und iPhone, alle Kapitel, Drehansichten, keine Konsolenfehler, keine 404.
- Commit + Push, Vercel-Vorschau prüfen, erst dann Alias auf [slug].vercel.app.
- README im Objektordner = Projektgedächtnis: Planstand, Bauteil-Liste, jede Entscheidung mit Datum und wer sie getroffen hat,
  alle Job-IDs (`jobs.txt`), bekannte Schwächen. Projektblatt in Drive („ONYX Studio › Kunden › [Kunde]“) nach jedem Schritt aktualisieren.

### Credits (Higgsfield, Stand 12/2026)

Bild 2,25 Cr, Video 2 Cr/s (10 s = 20 Cr). Richtwert: je Haus außen ~270 Cr netto (~400 realistisch), je Wohnung bzw.
Wohnungstyp ~125 Cr netto (~200 realistisch); für das konkrete Objekt aus dem Kapitelplan neu rechnen. Vor dem Start schätzen und mir sagen; Korrekturrunden nach Freigabe sind teuer (bei Am Hagen 21 rund 1.500 Cr).

### Feste Regeln

- Alles als „KI-Visualisierung“ kennzeichnen; der Kunde gibt jedes Bild frei, bevor die Seite geteilt wird.
- Nie „ohne Besichtigung“, keine erfundenen Zahlen, kein „garantiert“. ONYX-Preise nie öffentlich.
- Nichts an den Kunden senden ohne mein OK. Mails nur von info@onyx-ai.de.
- Mit mir Deutsch, „du“, kritisch und ehrlich: Abweichungen, Unsicherheiten und eigene Fehler sofort sagen.

## PROMPT ENDE

---

## Checkliste aus Am Hagen 21 (typische KI-Fehler, jedes Mal prüfen)

| Was | Was schiefging | Prüfen |
|---|---|---|
| Wände/Türen/Treppen | (neu ab v3) | Draufsicht Plan-Modell über Grundriss, jedes KI-Bild über Modellansicht derselben Kamera |
| Garagen | 5 statt 4 Tore, offene Stellplätze als Garage | Tore einzeln zählen, Breite, offen/zu laut Grundriss UG |
| Treppen | Treppe vom Stellplatz hinauf statt von der Straße hinunter | Anfang, Ende, Richtung je Treppe |
| Aufzug | an der Hausecke statt neben dem Eingang | Wand und Nachbarbauteil laut Grundriss EG + Lageplan |
| Nebengebäude | Doppelgarage an der falschen Hausseite | Lage im Lageplan je Ansicht |
| Altbau/Anbau | Fassade in einer Flucht statt Vor-/Rücksprung | Vor-/Rücksprung laut Lageplan und Kundenskizze |
| Oberstes Geschoss | Balkon zu tief, Geschoss dazuerfunden | Balkontiefe in m, Geschosszahl laut Schnitt |
| Bäume | große Tannen, die weg sollen | alle Außenbilder + Fensterausblicke |
| Zeitraffer | Abriss + Baugrube statt Umbau | Bestand bleibt laut Plan? |
| Innenräume | gespiegelte Möbel, erfundene Balkontür | eine Fahrt je Raum, Rückbild für 360° |
| Handy | Aufzug außerhalb des Ausschnitts | Hochformat-Fokus je Standbild |

## Ehrliche Grenze (nicht Teil des Prompts)

Das Plan-Modell (Schritt 1b) ist exakt, weil es gerechnet ist. KI-Bilder und vor allem KI-Videos sind es nicht: Auch mit
Modellansicht als Referenz verrutschen Kanten, in Fahrten wandern Wände leicht mit. Deshalb: jedes Standbild überlagern, jeden
Clip per Kontaktbogen prüfen. Wo es exakt sein muss (Draufsicht, Grundriss-Kapitel), zeigt die Seite das Modell, nicht die KI.
Mehraufwand: rund ein halber bis ganzer Arbeitstag pro Objekt für das Modell, dafür deutlich weniger Korrekturrunden
(Am Hagen 21: ~1.500 Cr Korrekturen, fast alle wegen falsch platzierter Bauteile).

## Standard für alle neuen Objekte: Rundgang mit Standpunkten, im Scrollen (verbindlich, Marvin 28.12.2026)
Marvin: „Dann machen wir das in Zukunft so.“ Gilt für jedes neue Objekt; steht auch in der CLAUDE.md im Repo-Root. Noch nicht gebaut: erst an einem Objekt als Demo bauen und Marvin zeigen, dann bewerben.

Ziel: Der Käufer geht durch die Wohnung und kann sich an jeder Stelle komplett umschauen, ohne dass die KI Wände erfindet. Scrollen bleibt die Hauptbedienung, es ist eine Seite und nicht Flug plus getrennte Drehansicht.

Aufbau:
1. Jede Wohnung als einfaches Modell direkt aus dem Grundriss bauen (Wände, Türen, Fenster, Raumhöhen). Dann stehen die Wände zwangsläufig wie im Plan. Draufsicht des Modells über den Originalgrundriss legen und prüfen, bevor irgendein Bild entsteht.
2. Auf dem Grundriss einen Laufweg mit Standpunkten festlegen (Eingang, Flur, je Raum ein bis zwei Punkte, Balkon).
3. Je Standpunkt ein Rundumbild (360°) aus dem Modell. Die KI macht nur Oberflächen, Möbel und Licht; die Geometrie kommt aus dem Modell. Jedes Rundumbild gegen den Plan prüfen.
4. Seite: Scrollen bewegt den Käufer auf dem Laufweg von Standpunkt zu Standpunkt, ein Punkt wandert auf dem kleinen Grundriss mit. An jedem Standpunkt rastet das Scrollen kurz ein. Waagerecht ziehen dreht den Blick, senkrecht wischen oder scrollen geht weiter. Antippen eines Punkts auf dem Grundriss springt dorthin.
5. Blickrichtung beim Ankommen zeigt in Laufrichtung, damit auch reines Scrollen ohne Ziehen einen sinnvollen Rundgang ergibt.

Grenzen, ehrlich sagen: Zwischen zwei Standpunkten wird überblendet oder kurz gefahren, das ist kein freies Herumlaufen. Jeder Standpunkt kostet ein Rundumbild und eine Planprüfung. Aussicht aus den Fenstern weiter nur nach echten Fotos.

Erfahrung aus Am Hagen 21, die dazu geführt hat: Freie KI-Fahrten von Raum zu Raum erfinden Wände und Türen; ein Schwenk im Standbild zeigt nie die Wand hinter der Kamera; nachträgliche Änderungen außen gehen nur sauber über das Gerüst, nicht durch Einzeichnen in fertige Bilder.
