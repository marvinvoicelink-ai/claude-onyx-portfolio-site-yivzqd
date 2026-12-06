import type { Metadata } from "next";
import Footer from "@/components/Footer";
import AnfrageSticky from "@/components/immobilien/AnfrageSticky";
import WhatsAppKnopf from "@/components/immobilien/WhatsAppKnopf";
import {
  Angebot,
  AnfrageKnopf,
  Beweis,
  Etikett,
  frage,
  Fragen,
  Gruender,
  HELD_CSS,
  Held,
  KiHinweis,
  Kicker,
  LeistungsKarte,
  Probleme,
  WECHSEL_CSS,
  ZweiterKnopf,
} from "@/components/immobilien/bausteine";

/**
 * Landingpage für Bauträger (Anzeigen an Bauträger und Bauunternehmen).
 * Marvin, 28.11.2026: „Für Bauträger geht es nur darum, ihre Objekte schon zu
 * verkaufen, auch wenn sie noch nicht fertig sind … den Kunden zu zeigen, wie
 * die Wohnung und das Haus aussehen werden.“ Wir sind die Lösung: aus
 * Bauplänen und Baustellenfotos zeigen wir das Objekt komplett fertig.
 *
 * Erster Bildschirm = das Versprechen der Bauträger-Reels (Zeitraffer,
 * „Verkaufen, bevor es fertig ist“). Material nur aus ONYX-Beispielen.
 */

export type Markt = "es" | "de";

/**
 * Zwei Märkte, ein Aufbau (Marvin, 28.11.2026: „Baue bitte alles auch für den
 * deutschen Markt auf“). Spanien (/immobilien/bautraeger) zeigt die Villa auf
 * Mallorca, Deutschland (/immobilien/bautraeger/deutschland) ein
 * Mehrfamilienhaus im Neubaugebiet – beides Beispielprojekte, KI-Visualisierung.
 */
const MARKT = {
  es: {
    pfad: "/immobilien/bautraeger",
    titel: "Verkaufen, bevor es fertig ist – für Bauträger | ONYX Studio",
    kicker: "Für Bauträger & Bauunternehmen",
    held: { src: "/beispiele/projekt/media/hero.mp4", poster: "/beispiele/projekt/img/hero-poster.webp", label: "Zeitraffer: vom leeren Grundstück bis zur fertigen Villa" },
    bauphasen: [
      { bild: "/beispiele/projekt/img/bau-1.webp", phase: "Absteckung" },
      { bild: "/beispiele/projekt/img/bau-2.webp", phase: "Fundament" },
      { bild: "/beispiele/projekt/img/bau-3.webp", phase: "Rohbau" },
      { bild: "/beispiele/projekt/img/bau-4.webp", phase: "Fassade" },
      { bild: "/beispiele/projekt/img/bau-5.webp", phase: "So wird es" },
    ],
    zeitraffer: { src: "/assets/immobilien/zeitraffer.mp4", poster: "/assets/immobilien/zeitraffer.jpg", label: "Zeitraffer vom Grundstück bis fertig" },
    rundflug: { src: "/assets/immobilien/rundflug.mp4", poster: "/assets/immobilien/rundflug.jpg", label: "Rundflug um eine fertige Villa" },
    objektBeispiel: "z. B. 6 Villen im Rohbau, Wohnanlage mit 12 Einheiten",
    ogBild: "/beispiele/projekt/img/bau-5.webp",
  },
  de: {
    pfad: "/immobilien/bautraeger/deutschland",
    titel: "Verkaufen, bevor es fertig ist – für Bauträger in Deutschland | ONYX Studio",
    kicker: "Für Bauträger in Deutschland",
    held: { src: "/assets/immobilien/de/zeitraffer-quer.mp4", poster: "/assets/immobilien/de/zeitraffer-quer.jpg", label: "Zeitraffer: vom leeren Grundstück bis zum fertigen Mehrfamilienhaus" },
    bauphasen: [
      { bild: "/assets/immobilien/de/bau-1.webp", phase: "Grundstück" },
      { bild: "/assets/immobilien/de/bau-2.webp", phase: "Baugrube" },
      { bild: "/assets/immobilien/de/bau-3.webp", phase: "Rohbau" },
      { bild: "/assets/immobilien/de/bau-4.webp", phase: "Fassade" },
      { bild: "/assets/immobilien/de/bau-5.webp", phase: "So wird es" },
    ],
    zeitraffer: { src: "/assets/immobilien/de/zeitraffer-hoch.mp4", poster: "/assets/immobilien/de/zeitraffer-hoch.jpg", label: "Zeitraffer eines Mehrfamilienhauses von der Baugrube bis fertig" },
    rundflug: { src: "/assets/immobilien/de/flug-hoch.mp4", poster: "/assets/immobilien/de/flug-hoch.jpg", label: "Flug über Garten und Haus wie mit der Drohne" },
    objektBeispiel: "z. B. Mehrfamilienhaus mit 12 Wohnungen, 6 Reihenhäuser",
    ogBild: "/assets/immobilien/de/bau-5.webp",
    // Aus Plänen wird das Haus (Marvin, 30.11.2026, nach einem Instagram-Video:
    // „das können wir auch machen“). Plan und Bild zeigen dasselbe Beispielhaus.
    plaene: [
      { plan: "/assets/immobilien/de/plan-ansicht.jpg", fertig: "/assets/immobilien/de/haus-fertig.jpg", titel: "Ansicht aus dem Bauantrag", planAlt: "Ansicht eines Mehrfamilienhauses als Plan-Zeichnung (Beispiel)", fertigAlt: "Dasselbe Mehrfamilienhaus fertig gebaut, KI-Visualisierung" },
      { plan: "/assets/immobilien/de/plan-grundriss.jpg", fertig: "/assets/immobilien/de/wohnung-fertig.jpg", titel: "Grundriss einer Wohnung", planAlt: "Grundriss einer Drei-Zimmer-Wohnung (Beispiel)", fertigAlt: "Dieselbe Wohnung fertig eingerichtet, KI-Visualisierung" },
    ],
  },
} as const;

type Plan = { plan: string; fertig: string; titel: string; planAlt: string; fertigAlt: string };

const BESCHREIBUNG =
  "Wir zeigen Ihr Haus oder Ihre Wohnung komplett fertig – außen, innen, jedes Zimmer eingerichtet. Aus Ihren Bauplänen und Baustellenfotos, damit Käufer schon in der Bauphase sehen, was sie kaufen. Für die ersten drei Bauträger, die sich eintragen, sind unsere 3D-Visualisierungen für das erste Objekt kostenlos.";

export function bautraegerMetadata(markt: Markt = "es"): Metadata {
  const m = MARKT[markt];
  return {
    title: m.titel,
    description: BESCHREIBUNG,
    alternates: { canonical: m.pfad },
    openGraph: { title: m.titel, description: BESCHREIBUNG, images: [m.ogBild], locale: "de_DE", type: "website" },
  };
}

const PROBLEME = [
  { titel: "Grundrisse versteht kaum ein Käufer.", text: "Wie groß ist das Wohnzimmer wirklich, wo fällt das Licht hin? Aus Strichen auf Papier macht sich niemand ein Bild von seinem Zuhause." },
  { titel: "Ein Außenrendering reicht nicht.", text: "Es zeigt die Fassade, aber nicht, wie es sich drinnen anfühlt. Gekauft wird drinnen: Küche, Blick, Schlafzimmer." },
  { titel: "Viele warten, bis es fertig ist.", text: "Niemand will die Katze im Sack kaufen. Also warten Käufer, bis sie durchgehen können – und reservieren bis dahin nicht." },
  { titel: "Die Bank will Verkäufe sehen.", text: "Viele Banken finanzieren erst weiter, wenn ein Teil der Einheiten verkauft ist. Jeder frühe Verkauf zählt." },
  { titel: "Eine Musterwohnung kostet – und kommt spät.", text: "Sie muss gebaut, eingerichtet und gezeigt werden. Und sie steht erst, wenn der Bau schon weit ist." },
  { titel: "Was nach der Übergabe leer steht, kostet.", text: "Jede Einheit, die erst nach der Fertigstellung verkauft wird, bindet Geld, das Sie im nächsten Projekt brauchen." },
];

const HEUTE = [
  {
    vorher: "/beispiele/media/p1-vorher.jpg",
    nachher: "/beispiele/media/p1-nachher.jpg",
    raum: "Wohnbereich mit Küche",
    vorherAlt: "Wohnbereich im Ausbau, echtes Foto",
    nachherAlt: "Derselbe Wohnbereich fertig eingerichtet, KI-Visualisierung",
  },
  {
    vorher: "/beispiele/media/p2-vorher.jpg",
    nachher: "/beispiele/media/p2-nachher.jpg",
    raum: "Offener Raum mit Kochinsel",
    vorherAlt: "Offener Raum im Ausbau, echtes Foto",
    nachherAlt: "Derselbe Raum mit Kochinsel, KI-Visualisierung",
  },
];

/** Die vier Schritte aus dem Erklärvideo (Reel 17), in derselben Reihenfolge. */
const ABLAUF = [
  { titel: "Ihre Pläne", text: "Grundrisse, Ansicht, Schnitt – so wie Ihr Architekt sie liefert. Mehr brauchen wir nicht." },
  { titel: "Das fertige Haus", text: "von außen und jede Wohnung eingerichtet, als KI-Visualisierung." },
  { titel: "Eigene Website", text: "Ihre Käufer gehen am Handy durch jeden Raum." },
  { titel: "Anzeigen", text: "Ihre Videos laufen bei Menschen, die gerade eine Immobilie suchen." },
];

const WHATSAPP_TEXT = "Guten Tag Herr Weiß-Drumm, ich habe Ihr Video für Bauträger gesehen. Wir haben ein Projekt mit Plänen und möchten sehen, was daraus wird.";

const VERTRIEB = [
  { titel: "Käufer legen sich früher fest", text: "Wer die fertige Wohnung gesehen hat, muss nicht bis zur Übergabe warten, um sich zu entscheiden." },
  { titel: "Ihr Vertrieb schickt einen Link", text: "Statt Grundriss-PDF, Baubeschreibung und Außenrendering: eine Seite, auf der alles ist – am Handy." },
  { titel: "Zur Baustelle kommen die Richtigen", text: "Wer nach dem Rundgang anfragt, weiß, was er will. Auch Käufer, die weit weg wohnen, kennen das Haus schon." },
];

export default function BautraegerPage({ markt = "es" }: { markt?: Markt } = {}) {
  const m = MARKT[markt];
  const BAUPHASEN = m.bauphasen;
  return (
    <main>
      <style>{HELD_CSS + WECHSEL_CSS}</style>

      <Held
        kicker={m.kicker}
        titel="Verkaufen, bevor es fertig ist."
        text="Wir zeigen Ihr Haus oder Ihre Wohnung komplett fertig – außen, innen, jedes Zimmer eingerichtet. Aus Ihren Bauplänen und Baustellenfotos, lange bevor der letzte Stein gesetzt ist. So sehen Ihre Käufer, was sie kaufen."
        knoepfe={
          <>
            <AnfrageKnopf />
            <ZweiterKnopf href="#heute">So sieht das aus</ZweiterKnopf>
          </>
        }
        punkte={["Aus Ihren Plänen und Fotos – die Architektur bleibt echt", "Jedes Bild geben Sie frei, bevor es online geht", "Immer gekennzeichnet als KI-Visualisierung"]}
        bild={
          <div className="relative overflow-hidden rounded-2xl" style={{ aspectRatio: "16 / 9", background: "#141414", border: "1px solid var(--hairline)" }}>
            <video src={m.held.src} poster={m.held.poster} autoPlay muted loop playsInline className="absolute inset-0 w-full h-full object-cover" aria-label={m.held.label} />
            <KiHinweis />
            <Etikett style={{ left: 12, bottom: 12, fontSize: 11 }}>Vom Grundstück bis fertig</Etikett>
          </div>
        }
      />

      {/* Das Problem */}
      <section className="py-16" style={{ background: "var(--near-black-2)" }}>
        <div className="mx-auto px-7" style={{ maxWidth: 1180 }}>
          <Kicker>Das Problem</Kicker>
          <h2 style={{ fontSize: "clamp(1.6rem, 3vw, 2.3rem)", marginBottom: 14, maxWidth: 820 }}>Sie verkaufen etwas, das es noch nicht gibt.</h2>
          <p style={{ color: "var(--warm-grey-dim)", maxWidth: 640, lineHeight: 1.6, marginBottom: 36 }}>
            Sie wissen genau, wie das Haus wird. Ihr Käufer sieht eine Baugrube, einen Grundriss und eine Baubeschreibung.
          </p>
          <Probleme punkte={PROBLEME} />
        </div>
      </section>

      {/* Die Lösung: heute vs. so sieht es der Käufer */}
      <section id="heute" className="py-16" style={{ scrollMarginTop: 80 }}>
        <div className="mx-auto px-7" style={{ maxWidth: 1180 }}>
          <Kicker>Unsere Lösung</Kicker>
          <h2 style={{ fontSize: "clamp(1.6rem, 3vw, 2.3rem)", marginBottom: 14, maxWidth: 860 }}>Wir zeigen Ihr Objekt fertig – bevor es fertig ist.</h2>
          <p style={{ color: "var(--warm-grey-dim)", maxWidth: 680, lineHeight: 1.6, marginBottom: 36 }}>
            Aus Bauplänen und Fotos von der Baustelle entsteht das fertige Haus. Ihre Käufer sehen jedes Zimmer so, wie es einmal aussieht – heute, nicht erst bei der Übergabe.
          </p>
          <div className="grid gap-8 md:grid-cols-2">
            {HEUTE.map((h) => (
              <figure key={h.raum}>
                <h3 style={{ fontFamily: "var(--font-instrument-sans), sans-serif", fontWeight: 650, fontSize: "1.02rem", marginBottom: 12 }}>{h.raum}</h3>
                <div className="grid grid-cols-2 gap-2.5">
                  <div className="relative overflow-hidden rounded-xl" style={{ aspectRatio: "3 / 4", background: "#1b1b1b" }}>
                    <img src={h.vorher} alt={h.vorherAlt} className="absolute inset-0 w-full h-full object-cover" loading="lazy" />
                    <Etikett style={{ top: 10, left: 10 }}>Heute</Etikett>
                  </div>
                  <div className="relative overflow-hidden rounded-xl" style={{ aspectRatio: "3 / 4", background: "#1b1b1b", outline: "1px solid rgba(232,163,61,.55)", outlineOffset: -1 }}>
                    <img src={h.nachher} alt={h.nachherAlt} className="absolute inset-0 w-full h-full object-cover" loading="lazy" />
                    <KiHinweis />
                  </div>
                </div>
                <figcaption className="grid grid-cols-2 gap-2.5 mt-2.5" style={{ fontSize: 13.5, lineHeight: 1.45 }}>
                  <span style={{ color: "var(--warm-grey-dim)" }}>Heute auf der Baustelle – echtes Foto</span>
                  <span style={{ color: "var(--amber)" }}>So sieht es Ihr Käufer</span>
                </figcaption>
              </figure>
            ))}
          </div>
          <p style={{ color: "var(--warm-grey-dim)", fontSize: "0.97rem", lineHeight: 1.6, marginTop: 28, maxWidth: 720 }}>
            Fenster, Decke und Grundriss bleiben, wie sie gebaut werden. Ergänzt wird, was noch fehlt: Böden, Küche, Möbel, Licht.
          </p>
        </div>
      </section>

      <Beweis
        knopf="Pläne schicken – 3D-Visualisierung kostenlos"
        titel="Schicken Sie uns Ihre Pläne. Wir zeigen Ihnen, was daraus wird."
        text="Sie müssen uns nichts glauben. Schicken Sie uns die Pläne Ihres Projekts – gern dazu Fotos vom Grundstück oder vom Rohbau. Wir machen daraus das fertige Haus: außen, innen, jedes Zimmer eingerichtet. Für die ersten drei Bauträger, die sich eintragen, sind unsere 3D-Visualisierungen für das erste Objekt kostenlos."
        reicht={["Grundrisse und Ansichten – als PDF oder Foto", "Baubeschreibung oder Ausstattungsliste", "Fotos vom Grundstück oder Rohbau, falls vorhanden – Handyfotos reichen"]}
        schritte={[
          { titel: "Anfrage senden", text: "Kurz eintragen, um welches Projekt es geht. Marvin ruft Sie an." },
          { titel: "Pläne schicken", text: "Per Mail – Marvin sagt Ihnen im Gespräch, wohin." },
          { titel: "Ergebnis ansehen", text: "Sie sehen das fertige Haus, bevor irgendetwas online geht." },
        ]}
      />

      {/* Aus Plänen wird das Haus – und warum das für die Finanzierung zählt */}
      <section id="plaene" className="py-16" style={{ scrollMarginTop: 80 }}>
        <div className="mx-auto px-7" style={{ maxWidth: 1180 }}>
          {"plaene" in m && (
            <>
              <Kicker>Aus Plänen wird ein Haus</Kicker>
              <h2 style={{ fontSize: "clamp(1.6rem, 3vw, 2.3rem)", marginBottom: 14, maxWidth: 860 }}>Sie haben nur Pläne? Mehr brauchen wir nicht.</h2>
              <p style={{ color: "var(--warm-grey-dim)", maxWidth: 700, lineHeight: 1.6, marginBottom: 36 }}>
                Grundrisse und Ansichten aus Ihrem Bauantrag reichen – als PDF oder einfach als Foto vom Plan. Daraus zeigen wir das fertige Haus und jede Wohnung eingerichtet. Die Pläne kommen weiter von Ihrem Architekten – wir machen daraus Bilder, die Käufer verstehen.
              </p>
              {/* Dasselbe Erklärvideo wie in der Anzeige (Reel 17), damit Besucher hier wiederfinden, was sie
                  angeklickt haben (Marvin, 02.12.2026). Mit Ton, deshalb startet es erst auf Klick. */}
              <div className="grid gap-8 md:grid-cols-[minmax(0,330px)_1fr] items-center" style={{ marginBottom: 44 }}>
                <figure style={{ width: "100%", maxWidth: 330, margin: "0 auto" }}>
                  <div className="relative overflow-hidden rounded-2xl" style={{ aspectRatio: "9 / 16", background: "#141414", border: "1px solid var(--hairline)" }}>
                    <video
                      src="/assets/immobilien/de/erklaervideo.mp4"
                      poster="/assets/immobilien/de/erklaervideo.jpg"
                      controls
                      playsInline
                      preload="none"
                      className="absolute inset-0 w-full h-full object-cover"
                      aria-label="Erklärvideo: Aus Bauplänen wird das fertige Haus"
                    />
                  </div>
                  <figcaption className="mono" style={{ fontSize: 11, letterSpacing: "0.06em", textTransform: "uppercase", color: "var(--warm-grey-faint)", marginTop: 10, textAlign: "center" }}>
                    Erklärvideo · 35 Sekunden · mit Ton · Beispiele, KI-Visualisierung
                  </figcaption>
                </figure>
                <div>
                  <h3 style={{ fontSize: "clamp(1.25rem, 2.2vw, 1.6rem)", marginBottom: 18 }}>In 35 Sekunden: Das machen wir aus Ihren Plänen.</h3>
                  <ol className="grid gap-3.5" style={{ marginBottom: 26 }}>
                    {ABLAUF.map((a, i) => (
                      <li key={a.titel} className="flex gap-3.5">
                        <span className="mono shrink-0 inline-flex items-center justify-center rounded-full" style={{ width: 28, height: 28, background: "var(--amber)", color: "#12141a", fontSize: 13, fontWeight: 700 }}>
                          {i + 1}
                        </span>
                        <span style={{ lineHeight: 1.5 }}>
                          <strong style={{ color: "var(--warm-grey)" }}>{a.titel}</strong>
                          <span style={{ color: "var(--warm-grey-dim)" }}> – {a.text}</span>
                        </span>
                      </li>
                    ))}
                  </ol>
                  <div className="flex flex-wrap gap-3">
                    <AnfrageKnopf text="Pläne schicken – 3D-Visualisierung kostenlos" />
                    <WhatsAppKnopf nachricht={WHATSAPP_TEXT} quelle="Bauträger DE: Erklärvideo" />
                  </div>
                </div>
              </div>
              {/* Gleicher Vergleich wie im Voiceover von Reel 16 („Früher hieß das …“), das auf #plaene landet */}
              <div className="grid gap-4 md:grid-cols-2" style={{ marginBottom: 40 }}>
                <div className="rounded-xl p-6" style={{ border: "1px solid var(--hairline)", background: "var(--near-black-2)" }}>
                  <p className="mono" style={{ fontSize: 11.5, letterSpacing: "0.12em", textTransform: "uppercase", color: "var(--warm-grey-faint)", marginBottom: 12 }}>Bisher</p>
                  <ul style={{ display: "grid", gap: 10, color: "var(--warm-grey-dim)", lineHeight: 1.5 }}>
                    <li>✕ Teure Renderings – meist nur von außen</li>
                    <li>✕ Eine Musterwohnung – teuer und erst spät fertig</li>
                    <li>✕ Käufer warten, bis sie durchgehen können</li>
                  </ul>
                </div>
                <div className="rounded-xl p-6" style={{ border: "1.5px solid var(--amber)", background: "var(--near-black-2)" }}>
                  <p className="mono" style={{ fontSize: 11.5, letterSpacing: "0.12em", textTransform: "uppercase", color: "var(--amber)", marginBottom: 12 }}>Mit ONYX</p>
                  <ul style={{ display: "grid", gap: 10, color: "var(--warm-grey)", lineHeight: 1.5 }}>
                    <li>✓ Ein PDF oder Foto vom Plan genügt</li>
                    <li>✓ Das fertige Haus und jede Wohnung eingerichtet – als KI-Visualisierung</li>
                    <li>✓ Eine eigene Website, durch die Käufer am Handy gehen</li>
                    <li>✓ Verkaufen ab den Plänen, schon vor Baubeginn</li>
                  </ul>
                </div>
              </div>
              <div className="grid gap-8 md:grid-cols-2" style={{ marginBottom: 40 }}>
                {(m.plaene as readonly Plan[]).map((p) => (
                  <figure key={p.titel}>
                    <h3 style={{ fontFamily: "var(--font-instrument-sans), sans-serif", fontWeight: 650, fontSize: "1.02rem", marginBottom: 12 }}>{p.titel}</h3>
                    <div className="grid grid-cols-2 gap-2.5">
                      <div className="relative overflow-hidden rounded-xl" style={{ aspectRatio: "3 / 4", background: "#fff" }}>
                        <img src={p.plan} alt={p.planAlt} className="absolute inset-0 w-full h-full object-cover" loading="lazy" />
                        <Etikett style={{ top: 10, left: 10 }}>Ihr Plan</Etikett>
                      </div>
                      <div className="relative overflow-hidden rounded-xl" style={{ aspectRatio: "3 / 4", background: "#1b1b1b", outline: "1px solid rgba(232,163,61,.55)", outlineOffset: -1 }}>
                        <img src={p.fertig} alt={p.fertigAlt} className="absolute inset-0 w-full h-full object-cover" loading="lazy" />
                        <KiHinweis />
                      </div>
                    </div>
                    <figcaption className="grid grid-cols-2 gap-2.5 mt-2.5" style={{ fontSize: 13.5, lineHeight: 1.45 }}>
                      <span style={{ color: "var(--warm-grey-dim)" }}>Plan-Zeichnung (Beispiel)</span>
                      <span style={{ color: "var(--amber)" }}>So sieht es Ihr Käufer</span>
                    </figcaption>
                  </figure>
                ))}
              </div>
            </>
          )}

          <div className="rounded-2xl p-7 md:p-9" style={{ border: "1.5px solid var(--amber)", background: "var(--near-black-2)" }}>
            <Kicker>Finanzierung</Kicker>
            <h2 style={{ fontSize: "clamp(1.4rem, 2.6vw, 2rem)", marginBottom: 14, maxWidth: 820 }}>Die Bank will Verkäufe sehen. Verkaufen Sie ab den Plänen.</h2>
            <p style={{ color: "var(--warm-grey-dim)", maxWidth: 760, lineHeight: 1.65, marginBottom: 22 }}>
              Viele Banken geben die Finanzierung erst frei, wenn ein Teil der Einheiten verkauft ist. Doch was es nur auf Papier gibt, verkauft sich schwer. Mit dem fertigen Haus im Bild, jeder Wohnung eingerichtet und einer eigenen Projektseite können Sie schon vor Baubeginn verkaufen. Ob und wann Ihre Bank finanziert, entscheidet die Bank – aber jeder frühe Kaufvertrag hilft.
            </p>
            <div className="flex justify-center">
              <AnfrageKnopf text="Pläne schicken – 3D-Visualisierung kostenlos" />
            </div>
          </div>
        </div>
      </section>

      {/* Bauphasen */}
      <section className="py-16" style={{ background: "var(--near-black-2)" }}>
        <div className="mx-auto px-7" style={{ maxWidth: 1180 }}>
          <Kicker>In jeder Bauphase</Kicker>
          <h2 style={{ fontSize: "clamp(1.6rem, 3vw, 2.3rem)", marginBottom: 14 }}>Verkaufsfähig ab dem ersten Spatenstich.</h2>
          <p style={{ color: "var(--warm-grey-dim)", maxWidth: 660, lineHeight: 1.6, marginBottom: 32 }}>
            Auf der Projektseite verfolgen Käufer den Baufortschritt – und sehen in jeder Phase schon das fertige Haus.
          </p>
          <ol className="flex gap-3 overflow-x-auto pb-3 snap-x snap-mandatory md:grid md:grid-cols-5 md:overflow-visible" style={{ scrollbarWidth: "thin" }}>
            {BAUPHASEN.map((b, i) => {
              const ziel = i === BAUPHASEN.length - 1;
              return (
                <li key={b.phase} className="snap-start shrink-0 w-[68%] sm:w-[40%] md:w-auto">
                  <div className="relative overflow-hidden rounded-xl" style={{ aspectRatio: "4 / 3", background: "#1b1b1b", outline: ziel ? "2px solid var(--amber)" : undefined, outlineOffset: -2 }}>
                    <img src={b.bild} alt={`${b.phase}, KI-Visualisierung (Beispielprojekt)`} className="absolute inset-0 w-full h-full object-cover" loading="lazy" />
                  </div>
                  <div className="flex items-baseline gap-2 mt-2.5">
                    <span className="mono" style={{ fontSize: 11.5, color: ziel ? "var(--amber)" : "var(--warm-grey-faint)" }}>{String(i + 1).padStart(2, "0")}</span>
                    <span style={{ fontSize: 15, fontWeight: 600, color: ziel ? "var(--amber)" : "var(--warm-grey)" }}>{b.phase}</span>
                  </div>
                </li>
              );
            })}
          </ol>
          <p className="mono" style={{ fontSize: 11, letterSpacing: "0.06em", textTransform: "uppercase", color: "var(--warm-grey-faint)", marginTop: 14 }}>
            Beispielprojekt · alle Bilder KI-Visualisierung
          </p>
        </div>
      </section>

      {/* Leistungen */}
      <section id="leistungen" className="py-16">
        <div className="mx-auto px-7" style={{ maxWidth: 1180 }}>
          <Kicker>Was Sie bekommen</Kicker>
          <h2 style={{ fontSize: "clamp(1.6rem, 3vw, 2.3rem)", marginBottom: 14 }}>Alles, was Ihr Vertrieb zum Zeigen braucht.</h2>
          <p style={{ color: "var(--warm-grey-dim)", maxWidth: 640, lineHeight: 1.6, marginBottom: 36 }}>Einzeln oder zusammen – Sie wählen, was Ihr Projekt braucht.</p>
          <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            <LeistungsKarte
              id="zeitraffer"
              titel="Zeitraffer vom Grundstück bis fertig"
              text="In Sekunden wächst Ihr Projekt aus der Baugrube bis zum fertigen Haus. Das Video, das in Ihren Anzeigen hängen bleibt."
              medium={{ art: "video", ...m.zeitraffer, ki: true }}
            />
            <LeistungsKarte
              id="einrichtung"
              titel="Jede Wohnung fertig eingerichtet"
              text="Ihre Musterwohnung, ohne eine zu bauen: jedes Zimmer mit Böden, Küche, Möbeln und Licht – als Bild und als Video."
              medium={{ art: "wechsel", vorher: "/beispiele/media/p3-vorher.jpg", nachher: "/beispiele/media/p3-nachher.jpg", vorherAlt: "Leeres Schlafzimmer im Neubau, echtes Foto", nachherAlt: "Dasselbe Schlafzimmer eingerichtet, KI-Visualisierung" }}
            />
            <LeistungsKarte
              id="rundgang"
              titel="Rundgang am Handy"
              text="Käufer gehen Raum für Raum durch die fertige Wohnung, mit Grundriss, Fläche und Preis – abends auf dem Sofa."
              medium={{ art: "video", src: "/assets/immobilien/rundgang.mp4", poster: "/assets/immobilien/rundgang.jpg", label: "Rundgang durch eine fertig eingerichtete Villa", ki: true }}
              beispiel={{ href: "/beispiele/projekt/#rundgang", text: "Beispiel durchgehen" }}
            />
            <LeistungsKarte
              id="projektseite"
              titel="Projektseite mit allen Einheiten"
              text="Alle Häuser oder Wohnungen mit Fläche, Grundriss, Preis und Status. Reserviert? Dann ändert sich eine Zeile, nicht zehn Exposés."
              medium={{ art: "bild", src: "/assets/immobilien/projektseite.jpg", alt: "Beispiel einer Projektseite mit allen Einheiten", ki: false, oben: true }}
              beispiel={{ href: "/beispiele/projekt/", text: "Beispielseite ansehen" }}
            />
            <LeistungsKarte
              id="anzeigen"
              titel="Anzeigen bei Menschen, die suchen"
              text="Ihre Videos laufen auf Facebook und Instagram bei Menschen, die gerade eine Immobilie suchen. Der Klick landet auf Ihrer Projektseite, nicht im Portal."
              medium={{ art: "bild", src: "/assets/immobilien/anzeigen.jpg", alt: "Beispiel einer Anzeige am Handy", ki: true }}
            />
            <LeistungsKarte
              id="rundflug"
              titel="Rundflug um das fertige Haus"
              text="Ein Flug um das Haus und durch die Räume, wie mit der Drohne – schon während noch gebaut wird."
              medium={{ art: "video", ...m.rundflug, ki: true }}
            />
          </div>
        </div>
      </section>

      {/* Was sich im Vertrieb ändert */}
      <section className="py-16" style={{ background: "var(--near-black-2)" }}>
        <div className="mx-auto px-7" style={{ maxWidth: 1180 }}>
          <Kicker>Für Ihren Vertrieb</Kicker>
          <h2 style={{ fontSize: "clamp(1.6rem, 3vw, 2.3rem)", marginBottom: 32 }}>Was sich im Verkauf ändert.</h2>
          <div className="grid gap-4 md:grid-cols-3">
            {VERTRIEB.map((v) => (
              <div key={v.titel} className="rounded-xl p-6" style={{ border: "1px solid var(--hairline)", background: "var(--near-black)" }}>
                <span aria-hidden="true" style={{ color: "var(--amber)", fontSize: 20 }}>→</span>
                <h3 style={{ fontFamily: "var(--font-instrument-sans), sans-serif", fontWeight: 650, fontSize: "1.1rem", lineHeight: 1.35, margin: "10px 0" }}>{v.titel}</h3>
                <p style={{ color: "var(--warm-grey-dim)", fontSize: "0.96rem", lineHeight: 1.6 }}>{v.text}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <Gruender warum="Ich habe zu oft gesehen, wie gute Projekte erst verkauft werden, wenn sie fertig sind – weil sich vorher niemand vorstellen konnte, wie sie aussehen. Deshalb zeige ich jedes Haus vom Rohbau bis fertig eingerichtet und bringe es per Anzeige zu Menschen, die gerade suchen." />

      <Angebot
        text="Sagen Sie uns, welches Projekt Sie gerade vermarkten. Marvin ruft Sie an und sagt Ihnen, wohin Sie die Pläne schicken – und Sie sehen das Ergebnis, bevor etwas online geht."
        rolle="Bauträger / Bauunternehmen"
        objektBeispiel={m.objektBeispiel}
        auswahl={["zeitraffer", "einrichtung", "rundgang", "projektseite", "anzeigen", "rundflug"]}
        whatsapp={markt === "de" ? WHATSAPP_TEXT : undefined}
      />

      <Fragen
        eintraege={[
          { f: "Ab wann geht das?", a: "Schon ab Plänen: Aus Grundrissen und Ansichten zeigen wir, wie Haus und Zimmer fertig aussehen. Mit Fotos vom Grundstück oder vom Rohbau wird es noch genauer – je weiter der Bau ist, desto mehr echte Architektur steckt im Bild." },
          { f: "Hilft das bei der Finanzierung?", a: "Indirekt. Viele Banken finanzieren erst, wenn ein Teil der Einheiten verkauft ist. Wir helfen Ihnen, schon ab den Plänen zu verkaufen. Die Entscheidung über die Finanzierung trifft Ihre Bank." },
          { f: "Ersetzt das den Architekten?", a: "Nein. Pläne und Bauantrag macht weiter Ihr Architekt. Wir machen aus seinen Plänen das, was Käufer verstehen: das fertige Haus, eingerichtete Wohnungen, Rundgang und Projektseite." },
          { f: "Sind die Bilder verbindlich?", a: "Nein. Sie zeigen, wie es aussehen kann, und sind als KI-Visualisierung gekennzeichnet. Verbindlich bleibt Ihre Baubeschreibung. Jedes Bild geben Sie frei, bevor es online geht." },
          { f: "Unser Projekt hat mehrere Einheiten. Geht das?", a: "Ja. Die Projektseite zeigt alle Einheiten mit Fläche, Grundriss, Preis und Status. Zeitraffer, Rundgang und eingerichtete Räume machen wir für die Haus- und Wohnungstypen, die Sie zeigen möchten." },
          { f: "Können Käufer verschiedene Ausstattungen sehen?", a: "Ja. Einzelne Räume zeigen wir auf Wunsch in Varianten, zum Beispiel mit hellem oder dunklem Boden – hilfreich, wenn Käufer sich für eine Ausstattung entscheiden sollen." },
          frage("Bauträger").haken,
          frage("Bauträger").kosten,
          frage("Bauträger").gehoert,
        ]}
      />

      <Footer lang="de" />
      <AnfrageSticky />
    </main>
  );
}
