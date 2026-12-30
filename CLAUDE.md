# onyx-ai.de

## Kunde
Onyx.AI (Marvin Weiß-Drumm, Einzelunternehmen, Landau in der Pfalz). Eigene
Portfolio-/Marketing-Site. Ziel: White-Label-Leistung (maßgeschneiderte
Systeme, gebaut & übergeben) als Kern-Angebot klar kommunizieren und direkten,
zuverlässig trackbaren Kontakt erzeugen (Kontaktformular als Haupt-CTA,
Infogespräch/Calendly/E-Mail als sekundäre Kontaktwege).

## Phase
Phase 1: Statisch, kein 3D, keine Scroll-Effekte. Live-Kriterium: Beim
ersten Scroll ist eindeutig erkennbar, was Onyx anbietet (White-Label-Systeme,
gebaut & übergeben) und wie man Kontakt aufnimmt (Formular/Infogespräch/E-Mail).

## Stack
Statisches Single-File-HTML (eingebettetes CSS/JS, kein Build-Schritt) ·
Deploy: Netlify (Netlify Forms für das Kontaktformular, kein eigenes
Backend/Server-Code; Formulardaten — Name, E-Mail, Nachricht — werden bei
Netlify verarbeitet, siehe Datenschutzerklärung)

## Design-Tokens
Farben: Near-Black `#111111` (Hintergrund) · Amber `#E8A33D` (Akzent/CTA) ·
Warm Light Grey `#F5F2EC` (Text auf Dunkel)
Fonts: Archivo (Headlines) · Instrument Sans (Body) · IBM Plex Mono
(Labels/Zahlen/Kicker)
Ton: dunkel, reduziert, Tech-Studio, hochwertig. Ansprache durchgängig "du".

## Angebotsmodell (verbindlich für alle Texte)
"Bauen & übergeben" — Onyx entwickelt maßgeschneiderte digitale Systeme
(Dashboards, Portale, interne Tools) im White-Label, übergibt sie vollständig
und zieht sich zurück. Kunde hostet selbst (DSGVO-konform, mit AVV), besitzt
Code und Daten vollständig.

Nie schreiben: "wir betreuen", "laufender Support inklusive", "gehostet bei
uns" o. Ä. — widerspricht dem Modell. White-Label heißt: Kunde besitzt und
hostet selbst, nicht dass Onyx einen gebrandeten Link hostet.

HausManager Pro ist Referenz/Beweis eines gebauten Systems, kein Produkt zum
Kaufen.

## Kernbotschaft Immobilien (verbindlich, Marvin 21.11.2026)
Für alle Texte an Makler und Bauträger: Startseite, /beispiele, Outreach-Mail
(CRM `lib/outreach/mail.ts`), Anzeigen, Instagram. Überall dasselbe sagen:

1. **Objekt komplett zeigen, vom Rohbau bis fertig:** der Bau im Zeitraffer,
   die Räume mit unserer KI fertig eingerichtet (auch wenn noch leer).
2. **Eigene Website zum Durchgehen:** Käufer gehen am Handy durch jeden Raum
   und sehen alle Daten (Fläche, Zimmer, Grundriss, Lage, Preis).
3. **Unsere Videos machen die Anzeigen interessant:** Sie laufen als Facebook-
   und Instagram-Anzeige bei Menschen, die gerade eine Immobilie suchen.
   Bewegte Bilder vom fertigen Haus bleiben beim Scrollen hängen und werden
   viel genauer angeschaut als Fotos. **Das bringt mehr Anfragen und mehr
   Verkäufe** – diese Kette (Video → Aufmerksamkeit → Anfrage → Verkauf) muss
   überall erkennbar sein.
4. **Die Website ist mehr wert als ein Video:** Das Video in der Anzeige weckt
   das Interesse, durch die Website geht man selbst – wer danach anfragt,
   kennt das Objekt schon.

5. **Warum Anzeigen mit uns funktionieren (Abgrenzung, Marvin 22.11.2026):**
   Die übliche Immobilienanzeige zeigt Fotos und schickt den Klick auf ein
   Portal-Inserat. Bei uns hält schon das Video an, und der Klick landet auf
   einer kompletten 3D-Scrollflug-Website nur für dieses Objekt – wer dort
   durch jeden Raum gegangen ist, fragt ernsthaft an. Dazu: schon im Rohbau
   verkaufen, alles aus einer Hand, Konto und Daten beim Kunden. Formulieren
   als „die übliche Anzeige“, nicht als „nur wir“ (Startseite: `ImmoAnzeigen`).

6. **Realistisch statt schematisch (Abgrenzung, Marvin 25.12.2026):** Die
   meisten Anbieter in unserem Feld liefern nur unrealistische, schematische
   Visualisierungen. Wir zeigen alles realistisch, außen wie innen, so wie beim
   Referenzprojekt Am Hagen 21. Das richtige Projekt ist realistisch, mit dem, was
   Bauträger wirklich brauchen – Lage, Ausblick, Umgebung, wie es in echt
   aussieht. Lage und Ausblick kommen aus echtem Material vom Grundstück
   (Fotos, Drohne), nicht aus der KI erfunden. In Texten als „die übliche Visualisierung“ formulieren, nicht als „nur wir“.
   KI-Bilder bleiben als „KI-Visualisierung“ gekennzeichnet; was der Plan nicht
   hergibt (z. B. Fassade ohne Ansichten), wird als Annahme benannt.

7. **Keine neuen Demos für Kunden (Marvin 25.12.2026):** Neue Interessenten
   bekommen vor dem Auftrag keine eigene Demo oder Vorschau mehr. Wem bis zum
   25.12.2026 eine Demo zugesagt wurde, der bekommt sie noch. Als Beispiel
   unserer Arbeit zeigen und verlinken wir das Referenzprojekt Am Hagen 21
   (`/objekte/am-hagen-21/`), das ist unsere richtige, bezahlte Arbeit. Demos
   und Vorschauen sind kostenlose Vorarbeit, nicht unsere richtige Arbeit; wer
   eine bekommt oder bekommen hat, bekommt den Hinweis, dass das fertige
   Projekt so aussieht wie das Referenzprojekt.

8. **Ablauf nach dem Auftrag: erst 3D-Modell, dann realistisch (Marvin
   25.12.2026):** Sobald der Auftrag da ist, bauen wir zuerst für uns ein
   3D-Modell nach den Plänen. Aus diesem Modell entstehen die realistischen
   Bilder und Videos wie beim Referenzprojekt. Das Modell ist unsere interne
   Arbeitsgrundlage, keine Demo für den Kunden und nicht das Ergebnis, das er
   bekommt.

9. **Wir verkaufen ein Gefühl (Leitgedanke, Marvin 25.12.2026):** Wir verkaufen
   keinen Rundflug und kein Rendering. Wir verkaufen ein Gefühl, an unsere
   Kunden und für ihre Kunden: Der Käufer soll das Gefühl haben, schon in
   seiner Wohnung zu stehen (Licht, Blick vom Balkon, Umgebung). Der Bauträger
   soll das Gefühl haben, dass sein Projekt so gesehen wird, wie er es geplant
   hat. Das Problem dahinter: Menschen wollen kaufen, können sich aber nicht
   vorstellen, wie Wohnung, Aussicht und Umgebung aussehen, und zögern deshalb.
   Texte und Gespräche beginnen bei diesem Problem, nicht bei der Technik.

10. **Was wir vom Kunden brauchen (Marvin 25.12.2026):** Nach dem Auftrag
    fordern wir an, bevor wir bauen: Grundrisse aller Geschosse mit Maßen,
    Ansichten und Schnitte, Lageplan, Wohnungsliste (Zimmer, Fläche, Preis,
    Status), Bau- und Ausstattungsbeschreibung, Fotos vom Grundstück, Fotos
    oder Video von der Aussicht (möglichst aus der Höhe der Geschosse), Fotos
    der Umgebung, Adresse, Projektname mit Logo und Farben, Ansprechpartner
    für Käufer-Anfragen und die Termine (Vertriebsstart, Baubeginn,
    Fertigstellung). Hilft, wenn vorhanden: 3D-Modell des Architekten,
    vorhandene Visualisierungen, Materialkonzept, Fotos vom Baufortschritt.
    Aussicht und Grundstück als echte Bilder sind Pflicht, weil Lage und
    Ausblick nicht aus der KI erfunden werden (Punkt 6).

Kurzform: „Vom Rohbau bis fertig eingerichtet: Käufer gehen am Handy durch
jeden Raum und sehen alle Daten – auf einer eigenen Website pro Objekt.“
Leitsatz Startseite: „Andere zeigen Bilder. Wir zeigen komplette Begehungen.“

Grenzen der Aussage:
- **Preise nie öffentlich** (Marvin, 22.11.2026): keine Beträge auf Website,
  /beispiele, Mail oder Infoblatt. Öffentlich nur „bezahlt wird pro Objekt“,
  „kein Abo“ und das Geschenk (s. u.). Die Preisliste steht intern im CRM
  (Skript & Preise, Produkte) und in Marvins Drive.
- **Geschenk nur im Kontingent** (Marvin, 06.12.2026, nach 04.12. „nichts mehr
  kostenlos“ – ohne Geschenk kamen keine Anfragen mehr): „Die ersten drei
  Kunden, die sich eintragen, bekommen ihr erstes Objekt geschenkt.“ Geschenkt
  ist die 3D-Visualisierung des ersten Objekts (außen und innen, eingerichtet);
  Website, Videos und Anzeigen sind kostenpflichtig, pro Objekt, kein Abo. Nie
  ein Geschenk ohne die Begrenzung auf die ersten drei schreiben. Die Anzeigen
  mit „Ihr erstes Objekt ist geschenkt“ (Reel 15/17) laufen trotzdem weiter.
- Keine Zahlen („3x mehr Anfragen“), bis es eigene Kampagnen-Zahlen gibt.
  „Mehr Anfragen und mehr Verkäufe“ ja, „garantiert“ oder Prozente nein.
- Nicht „ohne Besichtigung“ versprechen. Richtig: zur Besichtigung kommen
  Käufer, die schon wissen, was sie erwartet.
- Nicht behaupten, wir filtern Wohnungssuchende per Interessen heraus: Bei
  Immobilienanzeigen schränkt Meta die Zielgruppen-Auswahl ein (Sonderkategorie
  Wohnen). Die Anzeige selbst bringt die Suchenden, nicht ein Interessen-Filter.
- Freies Herumlaufen „wie im Spiel“ erst bewerben, wenn eine Demo davon
  existiert. Heute: Scroll-Website, durch die man Raum für Raum geht.
- KI-Bilder immer als „KI-Visualisierung“ kennzeichnen.

## Arbeitsweise Objekt-Visualisierung: begehbare Wohnung (verbindlich, Marvin 30.12.2026)
Gilt ab jetzt für jedes neue Objekt (Bauträger, Makler) und für alle Agenten und Chats, die Objektseiten bauen.
Ersetzt die Fassung vom 28.12.2026 („Rundgang mit Standpunkten“). Laufende Objekte werden nur auf Marvins Ansage umgebaut.

Vorlage: „Wohnung 2 zum Reingehen“ (Link steht im CRM-Repo, `laeufer/FIRMA.md`; hier nicht genannt, weil dieses Repo öffentlich ist und der Kunde die Wohnung noch nicht freigegeben hat) (Marvin: „So wie hier.“)

So sieht die Objektseite je Wohnung aus:
- **Der Käufer läuft selbst durch die Wohnung.** Boden antippen heißt dorthin gehen, ziehen heißt umsehen, auch nach hinten.
  Am Rechner zusätzlich Pfeiltasten/WASD.
- **Kleiner Grundriss** unten links mit Standort und Blickrichtung; ein Tipp auf den Grundriss geht dorthin.
- **Raumname** oben („Wohnung 2 · Flur“), wechselt beim Betreten eines Raums.
- **Startbild** mit Namen der Wohnung, einem Satz zur Lage und dem Knopf „Reingehen“.
- Start gleich hinter der Wohnungstür, Blick in die Wohnung.

So wird sie gebaut:
1. Die Wohnung als 3D-Modell direkt aus dem Grundriss (Wände, Türen, Fenster, Raumhöhen). Draufsicht des Modells über
   den Originalgrundriss legen und prüfen, bevor eingerichtet wird. Die Wände stehen dann zwangsläufig wie im Plan.
2. Einrichten und Licht einrechnen (Lichtkarten), damit es im Browser flüssig läuft, auch am Handy.
3. Wegenetz aus dem Modell: begehbare Fläche, Wände, Möbel, Raumnamen. Man kann nicht durch Wände oder Möbel gehen.
4. Aussicht vor den Fenstern nur aus echten Fotos vom Grundstück (Foto als ferne Kulisse), nie erfunden.
5. Vor der Freigabe: jeden Raum im Modell gegen den Plan prüfen, am Rechner und am Handy testen (Ladezeit, flüssig).

Grenzen:
- Kennzeichnung im Bild: „KI-Visualisierung“, sobald Möbel, Oberflächen oder Bilder von der KI stammen, sonst
  „Visualisierung“; dazu „Ausstattung und Möblierung unverbindlich“. Kunde gibt jede Wohnung frei, bevor sie online geht.
- Bewerben als „selbst durch die Wohnung gehen“ erst, wenn Marvin die Demo dafür freigibt (siehe Kernbotschaft Immobilien).
- Nur der Plan entscheidet, nie die KI. Außen weiter über ein plangenaues Gerüst; nachträgliche Änderungen gehen
  über Modell oder Gerüst, nie durch Einzeichnen in fertige Bilder.
- Kein Scrollen in der Wohnung, bis Marvin etwas anderes sagt (Marvin: „wie auf dem Link“; die Vorlage hat keines).
- Bauweg und Werkzeuge stehen im CRM-Repo unter `laeufer/werkzeuge/reingehen/`, die Regeln dazu in `laeufer/FIRMA.md`.

Warum: Bei Am Hagen 21 haben freie KI-Fahrten von Raum zu Raum Wände und Türen erfunden, ein Schwenk im Standbild zeigt
nie die Wand hinter der Kamera, und Drehungen je Raum kosten Credits und Planprüfung für jedes einzelne Bild. Im Modell
gibt es das alles einmal. Ausführlich: `docs/objekte/MASTER-PROMPT-objekt-3d-visualisierung.md`.

## Kontakt & Tracking
Kontaktformular (Netlify Forms) ist der primäre CTA seitenweit; jeder CTA-Button
öffnet ein Formular-Overlay (`ContactModal`, `openContactForm(quelle, thema)`).
Das Meta-Pixel-Event `Lead` feuert **nur, wenn ein Formular wirklich
abgeschickt wurde** (Entscheidung von Marvin, Stand 09/2026 — Facebook-Leads
sollen mit den Netlify-Einträgen übereinstimmen): erst wenn Netlify die
Absendung angenommen hat (`res.ok` in `handleSubmit` von `ContactSection`,
`ContactModal`, `DemoSignupSection`). Ein abgebrochener Versuch oder ein Fehler
zählt nicht. Ausnahme Anfrageformular der Immobilien-Landingpages
(`LeistungenAnfrage`): Es schreibt direkt ins CRM (`/api/anfrage`), `Lead` nach
dessen `res.ok`; Netlify ist dort nur Reserve, weil Netlify im Livetest am
30.11.2026 alle Anfragen annahm, aber keine ans CRM weiterleitete (vermutlich
Spamfilter).

**Keine WhatsApp-Buttons** mehr auf der Seite (Marvin, 09/2026). Ausnahme: die Anzeigen-Zielseite `/beispiele/` (statisch in `onyx-3d/public/beispiele/`) hat WhatsApp-Knöpfe direkt an Marvin (Marvin, 10/2026). Zweite Ausnahme: die Bauträger-Landingpage Deutschland (`/immobilien/bautraeger/deutschland`) hat einen WhatsApp-Knopf beim Erklärvideo (`#plaene`) und neben dem Anfrageformular (`WhatsAppKnopf`, Marvin, 02.12.2026); er feuert nur das Custom-Event `WhatsAppClick`, keinen `Lead`. An ihrer
Stelle steht „Infogespräch vereinbaren“: öffnet das Overlay mit Thema `info`
(Telefonnummer Pflicht, Feld „erreichbar“ für die Wunschzeit).

Calendly ist **kein** Lead mehr (Marvin, 09/2026), nur noch das Custom-Event
`CalendlyClick`. Alles liegt in `lib/trackLead.ts`; nirgends sonst wird `fbq`
für Leads aufgerufen.

**Woher der Lead kam.** Buttons, die nur zum Formular führen (Hero, Nav,
Mobilmenü, CTA-Banner, Preise, Gründer-Block, Sticky-CTA, Infogespräch …), feuern nur das
Custom-Event `ContactClick` und hinterlegen per `noteCtaSource()` ihren Namen im
`sessionStorage`. Wird das Formular danach abgeschickt, hängt der Name als
`content_name` am `Lead`. Nach dem Auslesen wird er gelöscht.

Ein Calendly-Embed (mit `calendly.event_scheduled`) ist bewusst **nicht**
eingebaut: die Datenschutzerklärung sagt zu, dass nichts von Calendly
nachgeladen wird. Pixel lädt nur nach Cookie-Zustimmung.

## Nicht-Ziele (Scope-Grenze)
- Kein 3D, keine Scroll-Choreografie, keine WebGL-Effekte in Phase 1
- Keine weiteren Leistungs-Sections (Automatisierung, Voice-Agenten, Shop-UI)
  in Phase 1 — Fokus ausschließlich auf White-Label als Kern-Angebot
- Kein CMS/Framework-Unterbau — einfache statische HTML-Datei bleibt Ziel
- Kein eigenes Formular-Backend/Server-Code — Netlify Forms übernimmt das
  Auffangen der Submits, keine zusätzliche Infrastruktur

## Status / Nächster Schritt
White-Label-Section (Hero, Leistungsblock, Referenz-Card, Abgrenzung, CTAs)
als index.html gebaut, live auf Netlify unter onyx-ai.de. Kontaktformular
(Netlify Forms) als Haupt-CTA ergänzt für zuverlässiges Lead-Tracking.
