"use client";

import { trackWhatsAppKontakt } from "@/lib/trackLead";

const NUMMER = "4917632273522";

/**
 * WhatsApp direkt an Marvin auf der Zielseite der Bauträger-Anzeigen (Marvin,
 * 02.12.2026: „dass sie mir direkt per WhatsApp schreiben können“). Zweiter
 * Weg neben dem Anfrageformular. Zählt nicht als Lead – ein Klick ist noch
 * keine Anfrage (siehe lib/trackLead.ts).
 */
export default function WhatsAppKnopf({
  text = "Direkt per WhatsApp schreiben",
  nachricht,
  quelle,
}: {
  text?: string;
  /** Vorausgefüllter Text im Chat. */
  nachricht: string;
  /** Wo der Knopf steht – landet als content_name am Event. */
  quelle: string;
}) {
  return (
    <a
      href={`https://wa.me/${NUMMER}?text=${encodeURIComponent(nachricht)}`}
      target="_blank"
      rel="noopener"
      onClick={() => trackWhatsAppKontakt(quelle)}
      className="inline-flex items-center gap-2.5 rounded-[10px] px-5 py-4 font-semibold"
      style={{ background: "#25D366", color: "#0b1f12" }}
    >
      <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
        <path
          fill="currentColor"
          d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1.1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2l-.4-.2z"
        />
      </svg>
      {text}
    </a>
  );
}
