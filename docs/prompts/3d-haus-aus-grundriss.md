# Onyx 3D-Haus-Visualisierung – Musterprompt

Von Marvin am 06.12.2026 als Beispiel hinterlegt, kurz „Onyx-Musterprompt“.
In Marvins Chatreihe gibt es dafür einen eigenen Chat gleichen Namens.
Der Prompt macht aus einem
Grundriss (und Fotos, falls vorhanden) ein 3D-Haus, durch das man am Handy
läuft – als eine einzige HTML-Datei.

Das ist eine Vorlage, kein Auftrag: gebaut wird erst, wenn ein Grundriss
mitgeschickt wird. Neue Aufträge dieser Art orientieren sich an Aufbau und Ton
(sechs Schritte, Alltagssprache, klares Endergebnis).

## Der Prompt (Wortlaut)

Ich gebe dir einen Grundriss und, falls ich welche habe, Fotos vom Haus. Bau daraus ein 3D-Haus, durch das man auf dem Handy einfach durchlaufen kann. Am Ende will ich eine einzige HTML-Datei.

Arbeite diese sechs Schritte der Reihe nach ab:

**1. Grundriss und Fotos lesen**
Lies alle Maße ab und schreib sie in eine kurze Liste: Außenmaße, jeder Raum mit Breite und Tiefe, jede Tür und jedes Fenster mit Position, dazu Terrasse und Garten. Rechne in Metern, Nullpunkt ist die Ecke oben links. Fehlt ein Maß, miss es am Maßstab der Zeichnung ab und schreib "geschätzt" dahinter. Habe ich Fotos dabei, übernimm daraus Farben, Böden und Materialien. Ohne Fotos nimmst du helle Wände, Holzboden und warme Farben.

**2. Wände maßgetreu nachziehen**
Zieh jede Wand an genau der Stelle hoch, an der sie im Plan steht, 2,60 m hoch, außen dicker als innen. Türen und Durchgänge sind echte Öffnungen, durch die man gehen kann. Bei Fenstern bleibt unten eine Brüstung und oben ein Sturz stehen, Terrassentüren sind aus Glas und gehen bis zum Boden. Eine davon steht offen.

**3. Küche, Wohnzimmer und Terrasse einrichten**
Stell in jeden Raum die Möbel, die im Plan eingezeichnet sind, in echter Größe und an der richtigen Stelle. Möbel bestehen aus mehreren Teilen und sehen aus wie Möbel, nicht wie Kisten. Auch Terrasse, Rasen und Pool baust du mit, wenn sie im Plan stehen.

**4. Echtes Sonnenlicht**
Die Sonne steht schräg, scheint durch die Fenster und wirft weiche Schatten auf den Boden. Drinnen muss es trotzdem überall hell genug sein. Draußen gibt es Himmel.

**5. Das Haus als Webseite bauen**
Alles kommt in eine einzige HTML-Datei, die 3D-Bibliothek Three.js lädst du von cdnjs.cloudflare.com. Keine weiteren Dateien, keine Bilder aus dem Netz.

- Am Anfang sieht man das Haus schräg von oben ohne Dach, dazu einen Knopf "Reingehen".
- Danach läuft man auf Augenhöhe (1,60 m) durchs Haus. Am Handy: linker Daumen läuft, rechter Daumen schaut sich um. Am Computer: Pfeiltasten oder WASD und Maus ziehen.
- Durch Wände kommt man nicht, durch Türen schon.
- In einer Ecke liegt der kleine Grundriss mit einem Punkt, wo man gerade steht. Tippt man dort auf einen Raum, steht man drin.
- Der Name des Raums steht oben im Bild.
- Es muss auf einem normalen Handy flüssig laufen, auch hochkant.

**6. Prüfen und als einen Link teilen**
Geh in Gedanken einmal von der Haustür durch jeden Raum bis auf die Terrasse und prüf, ob jede Tür breit genug ist und kein Möbelstück im Weg steht. Behebe, was nicht passt. Danach gib mir die fertige Datei und erklär mir in drei kurzen Sätzen, wie ich daraus einen Link mache, den mein Kunde auf dem Handy öffnen kann.

## Anmerkungen (von Claude, nicht Teil des Prompts)

Lücken, die bei einem echten Kundenobjekt auffallen werden:

- **Maße vor dem Bauen freigeben.** Der Prompt baut nach Schritt 1 sofort
  weiter. Ein falsch abgelesener Maßstab macht alles Weitere falsch – bei
  Kundenobjekten die Maßliste erst zeigen lassen und bestätigen.
- **Schatten gegen Tempo.** Weiche Schatten und „flüssig am Handy“ ziehen
  gegeneinander. Wenn beides nicht geht, gewinnt flüssig.
- **Nur eine Etage.** Treppen und mehrere Geschosse sind nicht geregelt.
- **Kein Fotorealismus.** Ohne Bilder aus dem Netz entsteht ein Modell aus
  einfachen Formen und Farben, nicht die Qualität der KI-Visualisierungen aus
  den Reels. Vor Kunden als „KI-Visualisierung“ kennzeichnen.
- **Prüfen heißt testen.** „In Gedanken durchgehen“ ersetzt keinen Test im
  Browser; in Claude Code die Datei wirklich öffnen und durchlaufen.

Bezug zur Kernbotschaft (`CLAUDE.md`): Freies Herumlaufen „wie im Spiel“ wird
erst beworben, wenn eine Demo davon existiert. Dieser Prompt ist der Weg zu
dieser Demo, noch kein Angebot.
