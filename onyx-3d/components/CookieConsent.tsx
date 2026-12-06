"use client";

import { useEffect, useState } from "react";
import { usePathname } from "next/navigation";
import type { Lang } from "@/lib/i18n";

type Text = { lead: string; strong: string; rest: string; link: string; decline: string; accept: string };

// Kurz gehalten: Auf dem Handy nahm der alte Text fast die halbe Bildfläche
// ein und ging im dunklen Seitenhintergrund unter (Marvin, 30.11.2026).
const TEXT: Record<Lang, Text> = {
  de: {
    lead: "Wir nutzen ",
    strong: "Cookies für Werbe-Tracking (Meta Pixel)",
    rest: ", um zu sehen, welche Anzeigen funktionieren. Ohne deine Zustimmung wird nichts geladen. Mehr in der ",
    link: "Datenschutzerklärung",
    decline: "Ablehnen",
    accept: "Akzeptieren",
  },
  es: {
    lead: "Usamos ",
    strong: "cookies de seguimiento publicitario (Meta Pixel)",
    rest: " para saber qué anuncios funcionan. Sin tu consentimiento no se carga nada. Más en la ",
    link: "política de privacidad (en alemán)",
    decline: "Rechazar",
    accept: "Aceptar",
  },
};

// Die Seiten für Makler und Bauträger siezen; der Banner dort auch.
const TEXT_SIE: Text = {
  ...TEXT.de,
  rest: ", um zu sehen, welche Anzeigen funktionieren. Ohne Ihre Zustimmung wird nichts geladen. Mehr in der ",
};

function siezen(pfad: string) {
  return /^\/(immobilien|objekte)(\/|$)/.test(pfad);
}

declare global {
  interface Window {
    fbq?: (...args: unknown[]) => void;
    _fbq?: unknown;
  }
}

type FbqQueueFn = ((...args: unknown[]) => void) & {
  callMethod?: (...args: unknown[]) => void;
  queue: unknown[];
  loaded?: boolean;
  version?: string;
};

const PIXEL_ID = "1809916830386915";

function loadMetaPixel() {
  if (!window.fbq) {
    const n = function (...args: unknown[]) {
      if (n.callMethod) {
        n.callMethod(...args);
      } else {
        n.queue.push(args);
      }
    } as FbqQueueFn;
    n.queue = [];
    n.loaded = true;
    n.version = "2.0";
    window.fbq = n;
    window._fbq = n;

    const script = document.createElement("script");
    script.async = true;
    script.src = "https://connect.facebook.net/en_US/fbevents.js";
    document.head.appendChild(script);
  }

  window.fbq?.("init", PIXEL_ID);
  window.fbq?.("track", "PageView");
}

export default function CookieConsent({ lang }: { lang: Lang }) {
  const pfad = usePathname() ?? "";
  const t = lang === "de" && siezen(pfad) ? TEXT_SIE : TEXT[lang];
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const consent = localStorage.getItem("onyx_consent");
    if (consent === "granted") {
      loadMetaPixel();
    } else if (consent !== "denied") {
      setVisible(true);
    }

    function onOpenSettings() {
      setVisible(true);
    }
    window.addEventListener("onyx-open-cookie-settings", onOpenSettings);
    return () => window.removeEventListener("onyx-open-cookie-settings", onOpenSettings);
  }, []);

  function accept() {
    localStorage.setItem("onyx_consent", "granted");
    setVisible(false);
    loadMetaPixel();
    window.dispatchEvent(new Event("onyx-consent-changed"));
  }

  function decline() {
    localStorage.setItem("onyx_consent", "denied");
    setVisible(false);
    window.dispatchEvent(new Event("onyx-consent-changed"));
  }

  if (!visible) return null;

  // Abgesetzte Karte mit Amber-Rahmen statt einer Leiste in Seitenfarbe:
  // Die alte Leiste (#161616 auf #111111) war am Handy kaum zu erkennen.
  return (
    <div
      role="dialog"
      aria-live="polite"
      aria-label={t.strong}
      className="fixed left-0 right-0 bottom-0 px-3 sm:px-6"
      style={{ zIndex: 200, paddingBottom: "calc(12px + env(safe-area-inset-bottom))" }}
    >
      <div
        className="on-dark mx-auto flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between sm:gap-6 rounded-2xl"
        style={{
          maxWidth: 1180,
          background: "#202020",
          border: "1.5px solid var(--amber)",
          padding: "14px 16px",
          boxShadow: "0 10px 40px rgba(0,0,0,0.65), 0 0 0 1px rgba(0,0,0,0.4)",
        }}
      >
        <p style={{ color: "var(--warm-grey)", fontSize: "0.86rem", lineHeight: 1.5, maxWidth: "70ch", margin: 0 }}>
          {t.lead}
          <strong style={{ color: "#fff" }}>{t.strong}</strong>
          {t.rest}
          <a href="/datenschutz" style={{ color: "var(--amber)", textDecoration: "underline" }}>
            {t.link}
          </a>
          .
        </p>
        <div className="grid grid-cols-2 gap-3 sm:flex sm:shrink-0">
          <button
            type="button"
            onClick={decline}
            className="rounded-[10px] px-5 py-2.5 font-semibold btn-ghost"
            style={{ background: "transparent", color: "var(--warm-grey)", border: "1px solid rgba(245,242,236,0.55)", fontSize: 14 }}
          >
            {t.decline}
          </button>
          <button
            type="button"
            onClick={accept}
            className="rounded-[10px] px-5 py-2.5 font-semibold btn-amber"
            style={{ background: "var(--amber)", color: "#12141a", fontSize: 14 }}
          >
            {t.accept}
          </button>
        </div>
      </div>
    </div>
  );
}
