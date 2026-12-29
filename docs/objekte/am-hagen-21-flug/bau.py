# bau.py [--nur id,id]  -> erzeugt f/<id>/{d,m} und index.html aus index.vorlage.html
# Clips: flug/clips/<id>.mp4 (8 Bilder/s).  Standbilder: img/r/<bild>.webp, langsame Zufahrt (lokal, ohne KI).
import json, os, subprocess, sys, shutil, hashlib
from PIL import Image

S = os.path.dirname(os.path.abspath(__file__))
Z = "/home/user/claude-onyx-portfolio-site-yivzqd/onyx-3d/public/objekte/am-hagen-21"

GRUPPEN = [("Haus", "Haus"), ("Wohnung 2", "W2"), ("Wohnung 3", "W3"), ("Wohnung 1", "W1"), ("Wohnung 4", "W4"), ("Wohnung 5", "W5")]
W = {1: "Wohnung 2 · 160 m²", 2: "Wohnung 3 · 129 m²", 3: "Wohnung 1 · 197 m²",
     4: "Wohnung 4 · 261 m²", 5: "Wohnung 5 · 238 m²"}

# (id, gruppe, oben, unten, quelle, schnitt)   quelle: "clip" oder Bildname in img/r
K = [
 ("tal", 0, "Am Hagen 21 · Gevelsberg", "Originalfoto vom Grundstück", "tal-original", 0),
 ("altbau", 0, "Am Hagen 21", "Bestand heute · Originalfoto", "altbau", 1),
 ("aufbau01", 0, "Am Hagen 21", "", "clip", 0),
 # 28.12. Marvin: keine Abweichungen -> Zeitraffer endet am Rohbau mit Fenstern (0–3,0 s). Das verputzte Haus am Ende sah leicht anders aus
 # als die freigegebene Drehansicht (Turmfarbe, Vordach Südost); das fertige Haus zeigt die Südansicht danach.
 ("aufbau2", 0, "Am Hagen 21", "", "clip", 0),
 # 15.12. Marvin: „Lass den Rundflug lieber weg, bevor du etwas erfindest.“ Rundflug und Anflug (KI-Zwischenbilder) entfernt;
 # stattdessen die vier plangeprüften Seitenansichten als Standbilder.
 # 28.12. Marvin: „Es soll keine Abweichungen geben.“ Die vier Außen-Standbilder sind jetzt Einzelbilder der freigegebenen Drehansicht
 # (f/rund360/d 0001 Süd, 0091 Ost, 0181 Nord, 0271 West) -> Standbilder und Drehansicht zeigen dasselbe Haus. Nichts neu erzeugt.
 # 28.12. Marvin: „einmal komplett ums Haus fliegen“. Der Flug besteht aus jedem dritten Bild der freigegebenen Drehansicht (f/rund360,
 # Start und Ende Süd, über Ost, Nord, West). Keine KI, keine Credits. Die Bilder liegen fertig in f/hausflug (FERTIG_KAP).
 ("hausflug", 0, "Am Hagen 21", "Einmal ums Haus", "clip", 1),
 # 28.12. nachts (Marvin: Stellplatz links nicht in die Drehansicht, „Hauptsache, man kann ihn sehen. Irgendwo.“):
 # Südbild mit Außenstellplatz West und Außentreppe laut Plan 4001 / Ansicht Süd. Grundlage: Bild 352 der Drehansicht, Lage aus der
 # rekonstruierten Kamerabahn eingezeichnet, dann als Einzelbild nachgezeichnet (gpt_image_2_5, Job 65443a6d). Vorher: "aussen-sued".
 ("haus-sued", 0, "Am Hagen 21", "Südseite · Garagen und Stellplätze", "aussen-sued-stell", 1),
 ("haus-ost", 0, "Am Hagen 21", "Ostseite · Eingang und Aufzug", "aussen-ost", 1),
 # 28.12. Marvin: Aufzugseite stimmt in der Drehansicht (Freigabe 27.12.: Aufzugstür, Treppe, Stellplatz mit Stützmauer). Das Standbild Ost zeigt
 # das noch anders -> herausgenommen („lieber weniger zeigen, nichts erfinden“). Die Ostseite zeigt nur noch die Drehansicht.
 # ("haus-ost", 0, "Am Hagen 21", "Ostseite · Eingang und Aufzug", "haus-ost", 1),
 ("haus-nord", 0, "Am Hagen 21", "Nordseite · Straße", "aussen-nord", 1),
 ("haus-west", 0, "Am Hagen 21", "Westseite · Terrassen", "aussen-west", 1),
 # 15.12. Gesamtprüfung: x3 (Anflug Nord) entfernt – zeigte Fenster und ein Auto, die es im Plan nicht gibt. x4 beginnt nah am Eingang.
 # 17.12.: Eingang Nord als plangeprüftes Standbild (Ansicht Nord: fast ebenerdig, 2 Stufen); die KI-Fahrt x4 zeigte ca. 5 Stufen.
 # 28.12.: Nahbild Eingang Nord herausgenommen – zeigt die Nordseite anders als die Drehansicht
 # ("eingang-nord", 0, "Am Hagen 21", "Eingang Wohnung 2 · Nordseite", "eingang-nord", 1),
 ("x5", 1, W[1], "Eingang", "clip", 0),
 # 28.12. abends, Marvin: Drohnenfahrt soll wieder funktionieren (Seite ist Referenz). Neue Fahrten mit plangeprüftem Start- UND Endbild
 # bzw. langsame Fahrt nur aus dem geprüften Standbild; jede Fahrt Bild für Bild geprüft.
 # 28.12. Ali: Wände in W2/W3 falsch. Plan EG: hinter der Haustür W2 liegt der geschlossene Windfang (5,38 m²), Tür rechts in den Flur.
 # x5 zeigte hinter der Tür einen langen Flur bis ins Wohnen -> x5 endet jetzt an der Haustür, danach Windfang als plangeprüftes Standbild.
 ("w2-windfang", 1, W[1], "Windfang · Tür zum Flur", "clip", 1),
 # 06.12. Marvin: Schnitt der Wohnung zeigen – von der Tür durch den Flur ins Wohnen/Küche, Nebenräume ans Ende
 # 06.12. Marvin: Räume dürfen sich nicht widersprechen – je Wohnung nur EINE Fahrt durch den Wohnbereich (ab Tür, nach Grundriss).
 # Entfernt: *-lang, *-kueche, w?b/w1c (zeigten denselben Raum anders eingerichtet). Clips liegen weiter in clips/.
 # 28.12. Marvin: W2 genau wie im Plan. Plan EG: Südfront durchgehend verglast (Schiebeelemente 5,58 + 5,60 m, dazwischen nur ein Pfeiler).
 # Die Fahrt zeigte dort ein Wandstück mit Bild. Fahrt endet jetzt im Flur (0–2,4 s), der Wohnraum folgt als plangeprüftes Standbild.
 ("w2-tuer", 1, W[1], "Flur", "clip", 0),
 ("w2-wohnen", 1, W[1], "Kochen · Essen · Wohnen", "clip", 1),
 ("w2c", 1, W[1], "Balkon", "clip", 1),
 # 28.12. Raum-für-Raum-Abgleich: Schlafen W2/W3 als Standbild (dunkle Fensterrahmen wie im ganzen Haus; W2: Bett an der Nordwand wie im Plan)
 ("w2-schlafen", 1, W[1], "Schlafen", "clip", 1),
 ("w2-elternbad", 1, W[1], "Elternbad", "w2-elternbad", 1),
 ("w2-kind", 1, W[1], "Kind", "w2-kind", 1),
 ("w2-bad", 1, W[1], "Bad", "w2-bad", 1),

 # 06.12. Marvin: vor jeder Wohnung kurz zeigen, wie man hineinkommt. W3/W4/W5 liegen am Treppenhaus (Plan: TRH Ost), W1/W2 haben eigene Haustüren.
 ("w3-trh", 2, W[2], "Treppenhaus mit Aufzug · Erdgeschoss", "treppenhaus", 1),
 # 28.12.: w3-tuer zeigte den Wohnraum offen am Flur. Plan EG: Flur 13,80 m² geschlossen, rechts Tür Schlafen, am Ende WC, Gang nach rechts zum Wohnen.
 ("w3-flur", 2, W[2], "Eingang · Flur", "clip", 1),
 # 28.12.: Nordfenster laut Plan in der westlichen Wandhälfte (vorher über dem Esstisch) -> Standbild statt Fahrt
 ("w3-wohnen", 2, W[2], "Wohnen · Kochen", "clip", 1),
 ("w3-arbeiten", 2, W[2], "Kind", "w3-arbeiten", 1),
 ("w3b", 2, W[2], "Balkon", "clip", 1),
 ("w3-schlafen", 2, W[2], "Schlafen", "clip", 1),
 ("w3-bad", 2, W[2], "Bad", "w3-bad", 1),

 # w1-eingang (KI-Bild) am 06.12. wieder entfernt: zeigte die Treppe längs der Fassade mit offenem Vorplatz. Plan UG1: gerade Treppe, 14 Stufen x 19 cm,
 # quer zur Fassade von der Straße HINUNTER zur Tür WE1, schmal, neben/unter dem neuen Anbau. Neues Bild nur nach diesem Plan.
 # 28.12. nachts: W1/W4/W5 Raum für Raum gegen die Pläne (UG1 4002, OG 4004, DG 4005). W1 Kochen/Essen/Wohnen neu nach Plan
 # (Insel vorn, Küchenzeile Nordwand, Esstisch, 4,90-m-Öffnung zum Wohnen); die alte Fahrt endet deshalb im Flur (0–4,0 s).
 ("w1-tuer", 3, W[3], "Eingang · Flur", "clip", 1),
 ("w1-wohnen", 3, W[3], "Kochen · Essen · Wohnen", "clip", 1),
 ("w1d", 3, W[3], "Terrasse", "clip", 1),
 ("w1-schlafen", 3, W[3], "Schlafen", "clip", 1),
 ("w1-elternbad", 3, W[3], "Elternbad", "w1-elternbad", 1),
 ("w1-kind1", 3, W[3], "Kind 1", "w1-kind1", 1),
 ("w1-kind2", 3, W[3], "Kind 2", "w1-kind2", 1),
 ("w1-bad", 3, W[3], "Bad", "w1-bad", 1),

 ("ost-eingang", 4, W[4], "Eingang Obergeschosse · Aufzug", "ost-eingang", 1),
 # 15.12.: Treppenhaus-Bild zeigt die Haustür (nur EG richtig) -> im OG und DG nicht mehr gezeigt
 ("w4-tuer", 4, W[4], "Wohnen · Essen", "clip", 1),
 ("w4c", 4, W[4], "Balkon", "clip", 1),
 ("w4-schlafen", 4, W[4], "Schlafen", "clip", 1),
 ("w4-elternbad", 4, W[4], "Elternbad", "w4-elternbad", 1),
 ("w4-kind1", 4, W[4], "Kind 1", "w4-kind1", 1),
 ("w4-kind2", 4, W[4], "Kind 2", "w4-kind2", 1),
 ("w4-kind3", 4, W[4], "Kind 3", "w4-kind3", 1),
 ("w4-arbeiten", 4, W[4], "Arbeiten", "w4-arbeiten", 1),
 ("w4-bad", 4, W[4], "Bad", "w4-bad", 1),

 ("w5-tuer", 5, W[5], "Wohnen · Essen · Kochen", "clip", 1),
 ("w5-schlafen", 5, W[5], "Schlafen", "clip", 1),
 ("w5-elternbad", 5, W[5], "Elternbad", "w5-elternbad", 1),
 ("w5-kind1", 5, W[5], "Kind 1", "w5-kind1", 1),
 ("w5-kind2", 5, W[5], "Kind 2", "w5-kind2", 1),
 ("w5-arbeiten", 5, W[5], "Arbeiten", "w5-arbeiten", 1),
 ("w5-bad", 5, W[5], "Bad", "w5-bad", 1),
 # 06.12. Marvin: Schluss der Seite = von der Dachterrasse W5 hinaus übers Land
 ("w5c", 5, W[5], "Dachterrasse", "clip", 1),
 ("w5-ausflug", 5, W[5], "Blick übers Tal", "clip", 0),
]

# Vor diesen Kapiteln (Glasfront) hält der Scrollflug am Ende an (Marvin 02.12.)
HALT = {"altbau", "w2b", "w3-arbeiten", "w1c", "w4b", "w5b"}
STILL_N, ZOOM = 22, 0.09
# Ausschnitt je Clip in Sekunden (von, bis): schneidet Stellen weg, an denen die KI zwischen Start- und Endbild
# etwas erfindet oder springt (Prüfung 02.12.: x1 erfundene Landschaft, w2a Sprung am Ende, w1b/w4b Raum verformt sich)
# 29.12.: Wohnung 5 neu eingerichtet (Marvin: W4 und W5 sahen gleich aus). w5-tuer = neue Fahrt aus dem neu eingerichteten Standbild (0–4,5 s);
# w5c beginnt erst hinter dem Esstisch (ab 2,0 s), damit die alte Einrichtung nicht mehr zu sehen ist.
TRIM = {"w5-tuer": (0, 4.5), "w5c": (2.0, 6.58), "x5": (0, 2.2), "aufbau2": (0, 3.0), "w4-tuer": (0.9, 5.96), "w1-tuer": (0, 4.0), "w2-tuer": (0, 2.7), "w2-windfang": (0, 5.6), "w2-lang": (0, 11.0), "x1": (4.9, 6.6), "w2a2": (3.7, 6.6), "w2-essen": (0, 3.8), "w1a": (0, 3.8)}

# Hochkant-Ausschnitt (Handy) nicht mittig, sondern aufs Haus; Tempo < 1 = Kapitel scrollt schneller durch
CX = {"aufbau01": 0.65, "aufbau2": 0.65}
# Handy-Ausschnitt bei Standbildern: 0 = links, 0.5 = Mitte, 1 = rechts (Marvin 10.12.: im Treppenhaus Aufzug rechts sichtbar)
FOKUS = {"aussen-sued-stell": 0.01, "treppenhaus": 0.3}  # 15.12.: nach Grundriss EG liegt der Aufzug links
# Kapitel, die echte Fotos zeigen (Hinweis „Originalfoto“ statt „KI-Visualisierung“)
FOTO = {"tal", "altbau"}
# 28.12. gegen das Flimmern: Rundflug mit allen 360 Bildern (1° je Bild, Tempo entsprechend kleiner, Scrollweg bleibt gleich).
# Zeitraffer: Clips stärker geglättet (tmix 13 Bilder), Bildrate bleibt 7/s. FPS: andere Bildrate je Kapitel möglich.
FPS = {}
TEMPO = {"hausflug": 0.235, "aufbau01": 0.8, "aufbau2": 0.6, "w5-lang": 1.3, "drohne-b": 1.6, "rundflug": 1.1, "x3": 1.6, "x4": 1.2, "x5": 1.1, "w1-tuer": 1.3, "w2-tuer": 1.2, "w3-tuer": 1.3, "w4-tuer": 1.3, "w5-tuer": 1.3, "w5-ausflug": 1.6}

def still(bild, out):
    return STILL_N

FERTIG_KAP = {"hausflug"}  # Kapitel, deren Bildfolgen fertig angeliefert werden

def clip(cid, out):
    if cid in FERTIG_KAP: return len(os.listdir(f"{out}/d")) if os.path.isdir(f"{out}/d") else 0
    v = f"{S}/clips/{cid}.mp4"
    if not os.path.exists(v): return 0
    if cid in TRIM:
        a, b = TRIM[cid]; v2 = f"{S}/clips/{cid}-schnitt.mp4"
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", v, "-t", str(b - a), "-an", "-c:v", "libx264", "-crf", "12", v2]); v = v2
    r = subprocess.check_output(["bash", f"{S}/frames2.sh", v, out, str(CX.get(cid, 0.5)), str(FPS.get(cid, 7))]).decode()
    return len(os.listdir(f"{out}/d"))

nur = None
if "--nur" in sys.argv: nur = sys.argv[sys.argv.index("--nur") + 1].split(",")
kap = []
for cid, g, o, u, q, s in K:
    out = f"{Z}/f/{cid}"
    if nur is None or cid in nur:
        n = clip(cid, out) if q == "clip" else still(q, out)
    else:
        n = STILL_N if q != "clip" else (len(os.listdir(f"{out}/d")) if os.path.isdir(f"{out}/d") else 0)
    if not n: print("FEHLT", cid); continue
    e = {"id": cid, "n": n, "g": g, "o": o, "u": u, "s": s}
    if q != "clip": e["b"] = q
    if cid in HALT: e["h"] = 1
    if cid in FOTO: e["f"] = 1
    if q in FOKUS: e["x"] = FOKUS[q]
    if cid in TEMPO: e["t"] = TEMPO[cid]
    # Version für den Browser-Cache: ändert sich, sobald sich Bilder des Kapitels ändern
    h = hashlib.md5(str(n).encode())
    for fn in ([f"{Z}/img/r/{q}.webp"] if q != "clip" else [f"{out}/d/0001.webp", f"{out}/d/{n:04d}.webp", f"{out}/m/0001.webp"]):
        if os.path.exists(fn): h.update(open(fn, "rb").read())
    e["v"] = h.hexdigest()[:8]
    kap.append(e)
if kap: kap[0]["s"] = 0
# alte Kapitelordner, die nicht mehr gebraucht werden, melden (nicht löschen)
alt = sorted(set(os.listdir(f"{Z}/f")) - {k[0] for k in K})
t = open(f"{S}/index.vorlage.html").read()
assert t.count("/*GRUPPEN*/[]/*ENDE*/") == 1 and t.count("/*KAPITEL*/[]/*ENDE*/") == 1
t = t.replace("/*GRUPPEN*/[]/*ENDE*/", json.dumps([{"lang": a, "kurz": b} for a, b in GRUPPEN], ensure_ascii=False))
t = t.replace("/*KAPITEL*/[]/*ENDE*/", json.dumps(kap, ensure_ascii=False))
# Drehansicht: Umrundungen als Bildfolgen (10 Bilder/s für weiches Drehen)
# (Datei, Beschriftung, Schnitt (von, bis) oder None, Startposition 0..1[, rund])  rund=1: geschlossene 360°-Runde
ORBITS = [
    ("orbit-alt", "Haus heute", None, 0.0, 1),  # 15.12.: nur Originalfotos (Süd, Ost, Nordost, Nord, oben), lokal überblendet
    # 06.12. abends: nur Süd→Südost (0–8,6 s). Ost/Nord/West erfand die KI Bäume vor dem Haus und einen Stellplatz ohne Zufahrt (Marvin); laut Plan parken Autos nur auf dem Garagenhof Süd. Volle Runde erst wieder mit neuen Keyframes/Übergängen (Credits leer).
    # 09.12.: Außen komplett neu nach Plan. Keyframes S 17c3a74e, O 8d35f816, N d1a83b9c, W f3c7dd93. Süd→Ost, Ost→Nord, West→Süd als KI-Fahrt;
    # Nord→West ist eine Überblendung der geprüften Standbilder (die KI erfand dort eine zweite Garage am Westende).
    # 15.12. Marvin: nichts erfinden -> nur die vier plangeprüften Standbilder (Süd, Ost, Nord, West), lokal überblendet, keine KI-Zwischenbilder
    # 25.12. Marvin: echte, flüssige 360°-Drehung. 360 Bilder (1° je Bild, Bild 1 = Süd, dann Ost, Nord, West) aus zwei Fahrten um ein
    # plangenaues Gerüst (quer für d, hoch für m). Die Bilder liegen fertig in f/rund360 und werden hier nicht neu geschnitten (FERTIG).
    ("rund360", "Haus fertig", None, 0.0, 1),
    # 09.12. Marvin: auch in jeder Wohnung rundum drehen. Zwei Hälften zwischen Blick nach vorn (letztes Bild der Eingangsfahrt)
    # und plangeprüftem Blick zurück (nur Innenwände/Küche/Flur laut Grundriss). (…, rund, Gruppe)
    # 28.12.: Drehansicht W2 herausgenommen – sie zeigt noch das Wandstück in der Südfront (Plan: durchgehend verglast)
    # ("w2-rund", "Wohnung 2", None, 0.0, 1, 1),
    # 28.12.: Drehansicht W3 herausgenommen – Nordfenster dort noch an der alten Stelle
    # ("w3-rund", "Wohnung 3", None, 0.0, 1, 2),
    # 28.12.: Drehansicht W1 herausgenommen – zeigt noch den alten Wohnbereich
    # ("w1-rund", "Wohnung 1", None, 0.0, 1, 3),
    # 28.12. Marvin: in den Wohnungen nach rechts und links umschauen. W1–W3: Blick schwenkt im plangeprüften Weitwinkelbild des
    # Wohnbereichs (61 Ausschnitte von links nach rechts, Start Mitte). Keine KI, keine Credits, zeigt nur, was im geprüften Bild ist.
    ("w2-blick", "Wohnung 2", None, 0.5, 0, 1),
    ("w3-blick", "Wohnung 3", None, 0.5, 0, 2),
    ("w1-blick", "Wohnung 1", None, 0.5, 0, 3),
    ("w4-rund", "Wohnung 4", None, 0.0, 1, 4),
    ("w5-rund", "Wohnung 5", None, 0.0, 1, 5),
]
FERTIG = {"rund360", "w1-blick", "w2-blick", "w3-blick"}  # Bildfolgen, die fertig angeliefert werden (nicht aus clips/<id>.mp4)
orbits = []
for eintrag in ORBITS:
    oid, label, schnitt, start = eintrag[:4]; rund = eintrag[4] if len(eintrag) > 4 else 0; grp = eintrag[5] if len(eintrag) > 5 else 0
    ov = f"{S}/clips/{oid}.mp4"
    od = f"{Z}/f/{oid}"
    if not (os.path.isdir(f"{od}/d") if oid in FERTIG else os.path.exists(ov)): continue
    if oid not in FERTIG and (nur is None or oid in nur or not os.path.isdir(f"{od}/d")):
        for s in ("d", "m"):
            shutil.rmtree(f"{od}/{s}", ignore_errors=True); os.makedirs(f"{od}/{s}")
        cut = ["-ss", str(schnitt[0]), "-t", str(schnitt[1] - schnitt[0])] if schnitt else []
        subprocess.check_call(["ffmpeg", "-v", "error", *cut, "-i", ov, "-vf", "fps=10,scale=1600:-2:flags=lanczos", "-c:v", "libwebp", "-quality", "60", "-compression_level", "6", f"{od}/d/%04d.webp"])
        subprocess.check_call(["ffmpeg", "-v", "error", *cut, "-i", ov, "-vf", "fps=10,crop=ih*4/5:ih,scale=768:960:flags=lanczos", "-c:v", "libwebp", "-quality", "56", "-compression_level", "6", f"{od}/m/%04d.webp"])
    on = len(os.listdir(f"{od}/d"))
    h = hashlib.md5(str(on).encode()); h.update(open(f"{od}/d/0001.webp", "rb").read()); h.update(open(f"{od}/d/{on:04d}.webp", "rb").read())
    orbits.append({"id": oid, "label": label, "n": on, "v": h.hexdigest()[:8], "start": start, "rund": rund, "g": grp, **({"foto": 1} if oid == "orbit-alt" else {})})
orbit = orbits or 0
assert t.count("/*ORBIT*/0/*ENDE*/") == 1
t = t.replace("/*ORBIT*/0/*ENDE*/", json.dumps(orbit))

open(f"{Z}/index.html", "w").write(t)
print(len(kap), "Kapitel,", sum(k["n"] for k in kap), "Bilder; nicht mehr gebraucht:", alt)
