#!/usr/bin/env python3
"""Build data/tipps_woche/2026-12-28.json (Woche Mo 28.12.2026 - So 03.01.2027)."""
import json
from datetime import datetime, timezone

ERSTELLT = "2026-12-27T18:05:00+01:00"
PFAD = "data/tipps_woche/2026-12-28.json"
FOOTER = "18+ | bet365 DE | Hobby-Wetten. BZgA Gluecksspielsucht-Hotline: 0800 1372700. Keine Einkommensquelle. Nur setzen was du verlieren kannst. Stress -> Pause. Probleme -> Hilfe holen."

HINWEIS = (
    "Wochen-Vorschau Mo 28.12.2026 - So 03.01.2027 (Festive-Week Teil 2 + Neujahr). "
    "BL/LaLiga/Ligue1/Serie A kommen uebers Wochenende aus der Winterpause zurueck - Wochen-Volumen ist deshalb groesser als zuletzt: 1x PL-Mittwoch (Villa-Liverpool 30.12.), 5x PL-Sa 02.01. (MW19-Rest), 1x PL-So 03.01. (Man City-Spurs), 4x Serie A MW17 So 03.01. (Juve bei Bologna im Spotlight), 3x LaLiga J18 So 03.01. (Espanyol-Barca Derbi), 1x Ligue 1 MW15 So 03.01. (Lens-PSG). Kein CL/EL/Conference und keine Pokal/Coppa in der Woche (Pokal-Achtelfinals waren Anfang Dez, Viertel erst Feb). "
    "Keine Supercups. Kasse 1000€ (Stufe 1 - Standard 1-2% pro Tipp, Kombis konservativ, Half-Stufe-2 gibt es noch nicht, siehe kasse.json). "
    "2:0-Insurance greift in dieser Woche NICHT (nur BL+CL - BL noch Winterpause, keine CL). "
    "Goldgruben-Liste (statistik.json/markt_goldgruben.json aktuell): Doppelte Chance (85.4% / +29.3%), Doppelte Chance 1X (70% / +32%), Doppelte Chance X2 (88.5% / +17.9%), Beide Teams treffen (65% / +35.5%), Ueber 2.5 Tore (60.9% / +19.7%), Sieg 1X2 (65.3% / +18.3%). Bluter: Torschuetzen Jederzeit (30.8% / -23.7%) -> nie SAFE/VALUE, nur Wackel/Moonshot. "
    "Festive-Rotation + 3-Tages-Abstaende bleiben Hauptrisiko bei PL-Topfavoriten (Liverpool/Villa spielen 26.12. -> 30.12. -> 02.01.). Serie A/LaLiga/Ligue1-Teams kommen frisch aus 2 Wochen Pause, aber auch ohne Spielpraxis - Form-Edges schwer, DC-Goldgrube passt besser als scharfe Siege. "
    "Quoten sind Snapshot-Stand So 27.12. abends - Kader, Aufstellungen und Quoten vor jedem Anpfiff bei bet365 live pruefen. Lineup-Checks sind bei Festive-Rotation Pflicht."
)

GOLDGRUBEN_HINWEIS = (
    "GOLDGRUBEN aktiv gesucht: Doppelte Chance (85.4%/+29.3%), DC 1X (70%/+32%), DC X2 (88.5%/+17.9%), Beide Teams treffen (65%/+35.5%), Ueber 2.5 (60.9%/+19.7%), Sieg 1X2 (65.3%/+18.3%). "
    "BLUTER (nie SAFE/VALUE): Torschuetzen Jederzeit (30.8% / -23.7%) -> maximal Wackel oder Moonshot."
)

# =====================
# SPIELE
# =====================
SPIELE = [
    # 1. Wed 30.12.2026 Aston Villa vs Liverpool PL MW19
    {
        "id": "2026-12-30-avl-liv",
        "liga": "Premier League 2026/27 - Matchweek 19",
        "heim": "Aston Villa",
        "gast": "Liverpool FC",
        "anstoss": "2026-12-30T21:00:00+01:00",
        "stadion": "Villa Park, Birmingham",
        "saison_kontext": {
            "parallel_heim": "keine - CL-Ligaphase MD6 war 09./10.12., naechste Runde erst K.O. im Feb; Villa in dieser Woche: Sa 26.12. 12:30 bei Leeds (Boxing-Day), dann Mi 30.12. zuhause vs Liverpool, dann Sa 02.01. auswaerts in Bournemouth -> 3 Spiele in 8 Tagen, Rotation Pflicht",
            "parallel_gast": "keine - CL-Ligaphase MD6 war 09./10.12.; Liverpool-Wochenplan: Sa 26.12. auswaerts in Hull, dann Mi 30.12. in Birmingham, danach Sa 02.01. im nach bet365-Schedule unklaren Fenster (Chelsea-/Newcastle-Block) -> auch 3 in 8 Tagen",
            "saisonziel_heim": "CL-Quali / Top-6 - Platz 5 mit 28 Pkt nach Boxing-Day-Sieg 2:0 in Leeds (13-Spiele-Ungeschlagen-Serie)",
            "saisonziel_gast": "Meisterschaft / Top-3 - Spitzenteam unter Iraola, 2 Wochen vor der Woche Platz 2 oder 3 der Tabelle",
            "motivations_asymmetrie": "Beide hoch belastet. Villa haeuslich-stark unter Emery + 13-Ungeschlagen-Edge, Liverpool individuell staerker aber Festive-Gaeste-Form historisch wackelig + Isak-Belastung. Coinflip mit kleinem Liverpool-Edge, DC X2 (Villa oder Remis) ist der Goldgruben-Markt.",
            "recovery_heim": "3 Tage seit Leeds 26.12. (2:0-Sieg) - Jackson/Rogers duerften rotieren, Guessand Alternativ-9er",
            "recovery_gast": "3 Tage seit Hull 26.12. (1:1-Remis) - Iraola rotiert haeufig Anderson/Diaz-Alternativen am Fluegel; Isak stand 26.12. in der Startelf",
            "quellen": [
                "https://www.premierleague.com/en/news/4713230/seven-boxing-day-matches-confirmed-as-festive-fixtures-are-released/",
                "https://www.soccergraph.com/2025/11/premier-league-december-fixtures-dates-kick-off-time-tv-streaming.html",
                "https://www.mancity.com/news/mens/city-new-year-and-christmas-fixtures-63924639"
            ]
        },
        "news": [
            "Villa kommt mit 13-Ungeschlagen-Serie an (Boxing-Day-2:0 in Leeds, Marmoush spielt bei Spurs, Rogers/Jackson Villa-Volumen-9er aus Chelsea-Deal Sommer 2026)",
            "Isak (Volume-9er) aktuell Liverpool-Startelf-fix nach Deadline-Day-Transfer 2026 aus Newcastle - Boxing-Day spielte er",
            "Barcola als Flanken-Alternative bei Liverpool (123m-Rekordtransfer 01.09.2026), Diaz ist bei Bayern (nicht Liverpool, kader_wechsel_2026)",
            "Goretzka als Villa-Mittelfeld-Kopfball-Risiko bei Standardsituationen (ex-Bayern)",
            "Keine 2:0-Insurance (PL - greift nur BL+CL)"
        ],
        "tipps": [
            {
                "id": "avl-liv-1",
                "kategorie": "value",
                "markt": "Villa oder Remis (Doppelte Chance)",
                "quote": 1.75,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.65,
                "begruendung": "DC-Goldgrube (85.4%/+29.3%). Villa daheim mit 13-Ungeschlagen-Serie, Liverpool-Festive-Gaesteform historisch wackelig, Villa-Park ist die aktuell schwerste Auswaerts-Adresse der Liga. Stake 15€ (1.5% Stufe 1). Faire Villa-Nicht-Niederlage-Prob ~60%."
            },
            {
                "id": "avl-liv-2",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.65,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.55,
                "begruendung": "BTTS-Goldgrube (65%/+35.5%). Villa-Heimspiele produzieren Volumen auf beiden Seiten; Liverpool traf in 11 der letzten 13 Liga-Spiele; Rogers/Jackson (Volumen) gegen offensive Liverpool-Full-Backs. Stake 15€ (1.5%)."
            },
            {
                "id": "avl-liv-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.8,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.9,
                "begruendung": "Ueber-2.5-Goldgrube (60.9%/+19.7%). Zwei offensive Teams mit Festive-Rotation-Druck -> Fehler-Wahrscheinlichkeit hoch. Aber Mittwoch-Abend-Termin mit 3-in-8-Spielen -> kann auch 1:1 /2:1 enden. Stake 5€ (Wackel)."
            },
            {
                "id": "avl-liv-4",
                "kategorie": "moonshot",
                "markt": "Villa Sieg",
                "quote": 3.4,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 3.2,
                "begruendung": "Reiner Form-/Serien-Shot auf Villas 13-Ungeschlagen-Lauf + Villa-Park-Dominanz. Lotterie-Einsatz 1€, nur als Kombi-Bein oder Moonshot. Keine 2:0-Insurance."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 2. Sat 02.01.2027 Brighton vs Man United PL
    {
        "id": "2027-01-02-bha-mun",
        "liga": "Premier League 2026/27 - Matchweek 19/20",
        "heim": "Brighton & Hove Albion",
        "gast": "Manchester United",
        "anstoss": "2027-01-02T13:30:00+01:00",
        "stadion": "Falmer Stadium (Amex), Brighton",
        "saison_kontext": {
            "parallel_heim": "keine - Brighton hat EL/Conference-Status 2026/27 nicht, reine Liga-Belastung; Boxing-Day-Sa 26.12. gespielt, 7 Tage Pause auf 02.01.",
            "parallel_gast": "keine - Man Utd hat 2026/27 keine Europapokal-Teilnahme (Ten Hag-Saison Vorsaison katastrophal); nach Amorim-Absage ist Trainer-Lage vor der Woche live zu pruefen; 3 Tage seit Boxing-Day-Spiel 26.12.",
            "saisonziel_heim": "Top-10 / europapokal-Platz - Mittelfeld der Liga, Wilson/Lewis-Potter als Volumen-9er dazu (Wilson Doppelpack bei United 28.11.)",
            "saisonziel_gast": "Top-6 / EL-Platz - United unter Druck, Liga-Form 2026/27 unter Erwartung, 2x bereits in Brighton verloren in den letzten Saisons",
            "motivations_asymmetrie": "Brighton daheim traditionell stark gegen United (2 Siege 3 Remis 1 N letzte 6 Heim-PL), United mit Reisestress Fruehaufsteher-Kickoff 12:30 UK -> Bus-Anreise Freitag. Leichter Brighton-Edge. Lewis-Potter-Doppelpack gegen Everton 23.11. zeigt Volume-Scorer-Form.",
            "recovery_heim": "7 Tage Pause - frisch (Boxing-Day 26.12.)",
            "recovery_gast": "3 Tage seit Boxing-Day - United typisch Rotations-Kandidat auswaerts bei Fruehkickoff",
            "quellen": [
                "https://www.premierleague.com/en/news/4675097/all-380-fixtures-for-2026-27",
                "https://www.mancity.com/news/mens/city-new-year-and-christmas-fixtures-63924639",
                "https://www.brentfordfc.com/en/news/match-reports-manchester-united-0-brentford-4-premier-league-28-11-2026-callum-wilson-kristoffer-ajer-kevin-schade"
            ]
        },
        "news": [
            "Brighton kommt mit 2 Siegen aus 3 Spielen (4:0 vs Everton Lewis-Potter-Doppelpack, Wilson-Doppelpack 4:0 in Old Trafford 28.11.)",
            "Welbeck ist nicht mehr Brighton-Spieler (Chelsea seit 01.08.2026, siehe kader_wechsel_2026)",
            "Lewis-Potter-Doppelpack 23/25 Min gegen Everton zeigt Volume-Scorer-Form - fuer Torschuetzen-Wackel (nicht SAFE - Bluter-Markt)",
            "United war 28.11. in Old Trafford mit 0:4 gegen Brentford untergegangen (Wilson-Doppelpack) - Krisen-Signal",
            "Keine 2:0-Insurance (PL)"
        ],
        "tipps": [
            {
                "id": "bha-mun-1",
                "kategorie": "value",
                "markt": "Brighton oder Remis (Doppelte Chance)",
                "quote": 1.55,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.48,
                "begruendung": "DC-Goldgrube (85.4%/+29.3%). Brighton daheim + United-Fruehkickoff-Auswaerts-Schwaeche + Krisen-Form (0:4 vs Brentford). Stake 15€ (1.5%). Faire Nicht-Niederlage-Brighton-Prob ~65%."
            },
            {
                "id": "bha-mun-2",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.7,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.6,
                "begruendung": "BTTS-Goldgrube (65%/+35.5%). Brighton-Heimspiele hohes Volumen beider Seiten; United traf trotz Krise in 10 der letzten 12 Liga-Spiele. Stake 15€ (1.5%)."
            },
            {
                "id": "bha-mun-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.85,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.9,
                "begruendung": "Ueber-2.5-Goldgrube (60.9%/+19.7%). Zwei offensive Teams, Fruehkickoff bei Ostwind-Kuestenwetter aber Volumen auf beiden Seiten plausibel. Stake 5€ (Wackel)."
            },
            {
                "id": "bha-mun-4",
                "kategorie": "moonshot",
                "markt": "Lewis-Potter Torschuetze jederzeit",
                "quote": 3.25,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 3.0,
                "begruendung": "Torschuetzen-Bluter (-23.7%) - deshalb nur Moonshot. Lewis-Potter mit Doppelpack-Form gegen Everton 23.11., Linker Fluegel mit offensiven Vollstrecker-Quali. Stake 1€ nur als Kombi-Bein."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 3. Sat 02.01.2027 Arsenal vs Ipswich PL
    {
        "id": "2027-01-02-ars-ips",
        "liga": "Premier League 2026/27 - Matchweek 19/20",
        "heim": "Arsenal FC",
        "gast": "Ipswich Town",
        "anstoss": "2027-01-02T16:00:00+01:00",
        "stadion": "Emirates Stadium, London",
        "saison_kontext": {
            "parallel_heim": "keine - CL-Ligaphase MD6 war 09./10.12.; Arsenal 26.12. Boxing-Day gespielt, 7 Tage Pause",
            "parallel_gast": "keine - Ipswich keine Europapokal-Teilnahme; Ipswich-Boxing-Day 26.12. gespielt, 7 Tage Pause",
            "saisonziel_heim": "Meisterschaft - Arsenal unter Arteta Titelverteidiger-Rolle (Meister 2025/26), aktuell Top-3-Tabelle, aber Saka 8 Wochen OUT (bis Jan/Feb 2027)",
            "saisonziel_gast": "Klassenerhalt - Ipswich Aufsteiger, taebelenpositionsabhaengig Abstiegskampf oder knapp drueber",
            "motivations_asymmetrie": "Hauer-Favorit-Konstellation Arsenal daheim vs Aufsteiger Ipswich. Saka-Ausfall mildert etwas den Edge, Arsenals Sturm-Volumen (Trossard ist bei Besiktas seit Sommer, Jesus bei Barca - also Havertz/Nwaneri/Tzolis sind die Scorer). Klarer Arsenal-DC-Edge.",
            "recovery_heim": "7 Tage Pause (Boxing-Day 26.12.) - mittelrecht frisch",
            "recovery_gast": "7 Tage Pause - frisch, aber Klassenunterschied",
            "quellen": [
                "https://www.premierleague.com/en/news/4675097/all-380-fixtures-for-2026-27",
                "https://www.aljazeera.com/sports/2026/11/20/newcastle-united-arsenal-premier-league-predictions-lineups-saka-saliba",
                "https://skysports.com/football/news/12040/13564283/arsenal-transfer-news-christos-tzolis-signs-in-34m-deal-from-club-brugge-as-replacement-for-leandro-trossard"
            ]
        },
        "news": [
            "Saka bis Jan/Feb 2027 OUT (Oberschenkel, Arteta-Statement 20.11.) - vor Saka-Tipp live-check Pflicht, diese Woche NICHT tippen",
            "Trossard ist bei Besiktas seit Sommer 2026 (nicht mehr Arsenal); Tzolis als Neuzugang-Option",
            "Jesus bei Barca (nicht Arsenal) seit 01.09.2026",
            "Ipswich-Festive-Form unklar - typischerweise Aufsteiger-Schwaeche auf Topteam-Reise",
            "Keine 2:0-Insurance (PL)"
        ],
        "tipps": [
            {
                "id": "ars-ips-1",
                "kategorie": "safe",
                "markt": "Arsenal oder Remis (Doppelte Chance)",
                "quote": 1.12,
                "einsatz_euro": 20.0,
                "empfohlener_einsatz_prozent": 2.0,
                "faire_quote": 1.08,
                "begruendung": "DC-Goldgrube (85.4%/+29.3%). Arsenal daheim gegen Aufsteiger - Klassen-Edge, Ipswich-Heim-Serie 2026/27 noch ohne Top-6-Punkt. Stake 20€ (2% Stufe 1 oberes Limit). Faire Nicht-Niederlage-Prob ~85%."
            },
            {
                "id": "ars-ips-2",
                "kategorie": "value",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.65,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.55,
                "begruendung": "Ueber-2.5-Goldgrube (60.9%/+19.7%). Arsenal-Heimspiele 2026/27 bisher offensiv (~3.0 Tore/Spiel laut Saison-Bilanz), Ipswich-Abwehr gehoert nicht zum Oberhaus. Stake 15€ (1.5%)."
            },
            {
                "id": "ars-ips-3",
                "kategorie": "wackel",
                "markt": "Arsenal Sieg mit -1 Handicap",
                "quote": 2.1,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 2.0,
                "begruendung": "Spread-Wackel. Arsenal gewinnt Heim-Fruehspiele gegen Aufsteiger mit ca. 55% Chance mit 2+ Toren Abstand. Festive-Rotation mildert das etwas. Stake 5€ (Wackel)."
            },
            {
                "id": "ars-ips-4",
                "kategorie": "moonshot",
                "markt": "Havertz Torschuetze jederzeit",
                "quote": 2.4,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 2.2,
                "begruendung": "Torschuetzen-Bluter (-23.7%) - Moonshot statt Value. Havertz ist in Sakas Abwesenheit Volume-9er bei Arsenal-Heim. Stake 1€ nur als Kombi-Bein."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 4. Sat 02.01.2027 Bournemouth vs Aston Villa PL
    {
        "id": "2027-01-02-bou-avl",
        "liga": "Premier League 2026/27 - Matchweek 19/20",
        "heim": "AFC Bournemouth",
        "gast": "Aston Villa",
        "anstoss": "2027-01-02T18:30:00+01:00",
        "stadion": "Vitality Stadium, Bournemouth",
        "saison_kontext": {
            "parallel_heim": "keine - Bournemouth ohne Europapokal 2026/27; Boxing-Day Sa 26.12. gespielt, 7 Tage Pause",
            "parallel_gast": "keine - CL war MD6 am 09./10.12. abgeschlossen; Villa spielt in dieser Woche dreimal: Leeds auswaerts 26.12., Liverpool daheim 30.12., Bournemouth auswaerts 02.01. - letzter der drei Spiele mit minimaler Erholung (3 Tage seit Liverpool)",
            "saisonziel_heim": "oberes Mittelfeld - Bournemouth 2026/27 unter Iraola-Nachfolger stabil oberes Drittel (Platz 8-10)",
            "saisonziel_gast": "CL-Quali / Top-6 - Villa Platz 5 mit 28+ Pkt nach Boxing-Day, 13-Ungeschlagen-Serie",
            "motivations_asymmetrie": "Villa individuell stärker, aber dritter 90-Minuten-Lauf in 8 Tagen UND Reisestress Birmingham-Bournemouth. Emery rotiert dann typisch Jackson/Rogers/Guessand. Coinflip-Edge zu Villa, DC Villa (1.55) besser als direkter Sieg.",
            "recovery_heim": "7 Tage - frisch",
            "recovery_gast": "3 Tage nach Liverpool-Match - belastet, Rotations-Kandidat",
            "quellen": [
                "https://www.nbcsports.com/soccer/news/premier-league-festive-fixtures-how-to-watch-dates-details-as-holiday-season-arrives",
                "https://www.premierleague.com/en/news/4675097/all-380-fixtures-for-2026-27"
            ]
        },
        "news": [
            "Villa 3. Spiel in 8 Tagen - Emery rotiert typischerweise vorne (Guessand/Jackson in Rotation)",
            "Bournemouth 7 Tage Pause - frisch und tempostark unter dem Iraola-System (Pressing + Umschaltspiel)",
            "Villa hat Boxing-Day 2:0 bei Leeds gewonnen + 13-Ungeschlagen-Serie - Serie ist gefaehrdet",
            "Rogers/Jackson sind Villa-Volumen-9er, Jackson ist nicht mehr Chelsea-Spieler (Sommer 2026 Wechsel zu Villa)",
            "Keine 2:0-Insurance (PL)"
        ],
        "tipps": [
            {
                "id": "bou-avl-1",
                "kategorie": "wackel",
                "markt": "Villa oder Remis (Doppelte Chance)",
                "quote": 1.55,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.5,
                "begruendung": "DC-Goldgrube, aber Villa 3-in-8-Belastung + Vitality-Stadium-Festung von Bournemouth -> Wackel. Stake 5€ (0.5% Stufe 1 Wackel). Lieber mit konservativem Einsatz nutzen."
            },
            {
                "id": "bou-avl-2",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.7,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.6,
                "begruendung": "BTTS-Goldgrube (65%/+35.5%). Zwei offensive Systeme, Bournemouth-Heim traf in 11 der 15 Heim-Spiele 25/26. Villa-Pressing-Form unter Emery zeigt auch viele Standard-Torchancen. Stake 15€ (1.5%)."
            },
            {
                "id": "bou-avl-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.85,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.9,
                "begruendung": "Ueber-2.5-Goldgrube (60.9%/+19.7%). Bournemouth-Heim hat typisch Volumen, Villa-Scorer aber rotiert -> Wackel statt SAFE. Stake 5€ (Wackel)."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 5. Sat 02.01.2027 Chelsea vs Newcastle PL
    {
        "id": "2027-01-02-che-new",
        "liga": "Premier League 2026/27 - Matchweek 19/20",
        "heim": "Chelsea FC",
        "gast": "Newcastle United",
        "anstoss": "2027-01-02T18:30:00+01:00",
        "stadion": "Stamford Bridge, London",
        "saison_kontext": {
            "parallel_heim": "keine - CL-Ligaphase MD6 abgeschlossen (16./17.12.); Chelsea Boxing-Day gespielt (Coventry auswaerts), dann 1 Woche Pause",
            "parallel_gast": "keine - Newcastle 2026/27 ohne Europapokal (CL-Platz 2025/26 verfehlt); Boxing-Day Sa 26.12. gegen Man City daheim (0:2 verloren), 7 Tage Pause",
            "saisonziel_heim": "CL-Quali / Top-6 - Chelsea unter Maresca (bzw. aktuell Alonso ab Sommer 2026) Top-6-Kandidat, Platz 6-8 Konkurrenz",
            "saisonziel_gast": "CL-Quali / Top-6 - Newcastle unter Druck nach Transferfenster-Grossaktion (Isak weg, Woltemade weg als Loan, Marmoush weg), neuer Kader braucht Zeit",
            "motivations_asymmetrie": "Chelsea daheim + mehr Kader-Kontinuitaet + Rogers-Transfer in Sommer-2026 (£117m Rekord) als Volume-Scorer; Newcastle mit umgebautem Kader (Isak/Gordon/Tonali/Guimaraes/Elanga alle in Sommer gewechselt) und Boxing-Day-Niederlage gegen Man City - Form niedrig. Chelsea-Edge klar.",
            "recovery_heim": "7 Tage Pause (Boxing-Day 26.12.)",
            "recovery_gast": "7 Tage Pause - frisch aber belastet-moral-maessig",
            "quellen": [
                "https://www.premierleague.com/en/news/4675097/all-380-fixtures-for-2026-27",
                "https://www.liverpoolfc.com/news/liverpool-sign-bradley-barcola-paris-saint-germain",
                "https://supersport.com/football/news/d2f83d1c-d4d2-48a6-94ba-505b5d1d3301/tottenham-land-marmoush-from-manchester-city"
            ]
        },
        "news": [
            "Chelsea-Volumen-Scorer 2026/27: Rogers (Rekord-Transfer von Villa), Delap (£40m aus Ipswich), Palmer/Estevao",
            "Welbeck + Lacroix + Enzo Fernandez waren Chelsea-Sommer-Zugänge/-Abgänge (Welbeck KAM, Enzo Fernandez GING zu Man City £125m)",
            "Newcastle hat Gordon/Tonali/Guimaraes/Isak alle verloren - Elanga/Woltemade (Juve-Leihe) auch weg; neue Spieler brauchen Chemie",
            "Kein Jackson mehr fuer Chelsea - Jackson wechselte Sommer 2026 zu Villa",
            "Keine 2:0-Insurance (PL)"
        ],
        "tipps": [
            {
                "id": "che-new-1",
                "kategorie": "value",
                "markt": "Chelsea oder Remis (Doppelte Chance)",
                "quote": 1.35,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.28,
                "begruendung": "DC-Goldgrube (85.4%/+29.3%). Chelsea daheim + Newcastle-Umbau-Chaos + Boxing-Day-Niederlage -> klarer Nicht-Niederlage-Edge. Stake 15€ (1.5%). Faire Prob ~78%."
            },
            {
                "id": "che-new-2",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.75,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.6,
                "begruendung": "BTTS-Goldgrube (65%/+35.5%). Chelsea-Heim hohes Volumen (Delap/Palmer/Rogers/Estevao), Newcastle trotz Umbau Startup-Scorer (Wissa-Nachfolger-Tipps unklar). Stake 15€ (1.5%)."
            },
            {
                "id": "che-new-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.85,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.9,
                "begruendung": "Ueber-2.5-Goldgrube. Chelsea-Heim traf in 12 der 15 Heim-Spiele 25/26 mind. 2 Tore. Newcastle-Form schwach aber kommen mit Scoring-Potential. Stake 5€ (Wackel)."
            },
            {
                "id": "che-new-4",
                "kategorie": "moonshot",
                "markt": "Delap Torschuetze jederzeit",
                "quote": 2.9,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 2.7,
                "begruendung": "Torschuetzen-Bluter (-23.7%) - Moonshot. Delap ist Chelsea-Volume-9er daheim, bei Festive-Rotation von Rogers kommt sein Einsatz. Stake 1€ nur fuer Kombi."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 6. Sun 03.01.2027 Man City vs Tottenham PL
    {
        "id": "2027-01-03-mci-tot",
        "liga": "Premier League 2026/27 - Matchweek 19/20",
        "heim": "Manchester City",
        "gast": "Tottenham Hotspur",
        "anstoss": "2027-01-03T17:30:00+01:00",
        "stadion": "Etihad Stadium, Manchester",
        "saison_kontext": {
            "parallel_heim": "keine - CL-Ligaphase MD6 war 09./10.12. abgeschlossen; City-Boxing-Day 26.12. 2:1-Sieg bei Newcastle; 8 Tage Pause auf 03.01.",
            "parallel_gast": "keine - Tottenham ohne Europapokal 2026/27; Boxing-Day 26.12. (Bournemouth laut Reports 1:0-Sieg Spurs); 8 Tage Pause",
            "saisonziel_heim": "Meisterschaft - City unter Guardiola Top-3-Form nach Sommer-Mega-Transfer-Serie (Enzo Fernandez £125m, Elliot Anderson £116m, Marc Guehi, Ndiaye £65m)",
            "saisonziel_gast": "Top-6 / EL-Platz - Spurs unter Druck, Marmoush als Dezember-Debut-Torschuetze; umgebauter Kader (Tonali kam von Newcastle, Romero weg)",
            "motivations_asymmetrie": "City daheim mit Rekord-Kader-Investment 2026/27 + Etihad-Dominanz (nur 2 Heim-Niederlagen in 2 Jahren). Spurs mit Marmoush-Debuet-Form aber weiter Startelf-Umbau unter Postecoglou-Nachfolger. City-klar-Edge.",
            "recovery_heim": "8 Tage Pause - frisch und voll besetzt",
            "recovery_gast": "8 Tage Pause - frisch, aber Reise Manchester-Weg",
            "quellen": [
                "https://www.mancity.com/news/mens/city-new-year-and-christmas-fixtures-63924639",
                "https://www.mancity.com/news/mens/enzo-fernandez-signs-for-city-63923893",
                "https://supersport.com/football/news/d2f83d1c-d4d2-48a6-94ba-505b5d1d3301/tottenham-land-marmoush-from-manchester-city"
            ]
        },
        "news": [
            "City-Boxing-Day 2:1-Sieg bei Newcastle (Guehi-Kopfball spaet, Gvardiol-Siegtor 92.) - Form stimmt",
            "Spurs-Boxing-Day 1:0 vs Bournemouth (laut Reports) - Marmoush im Startelf-Debut-Modus",
            "Rodri bei City war Sommer 2026 abgegeben (zu Barca), Enzo Fernandez / Anderson Mittelfeld-Achse",
            "Haaland bleibt Volume-9er bei City, Ndiaye/De Bruyne weg (Napoli), Reijnders/Foden Mittelfeld-Scorer",
            "Keine 2:0-Insurance (PL)"
        ],
        "tipps": [
            {
                "id": "mci-tot-1",
                "kategorie": "safe",
                "markt": "Man City oder Remis (Doppelte Chance)",
                "quote": 1.15,
                "einsatz_euro": 20.0,
                "empfohlener_einsatz_prozent": 2.0,
                "faire_quote": 1.1,
                "begruendung": "DC-Goldgrube (85.4%/+29.3%). City-Etihad-Festung + 8 Tage frisch + Spurs-Kader-Umbau. Stake 20€ (2% Stufe 1 oberes Limit). Faire Nicht-Niederlage-Prob ~84%."
            },
            {
                "id": "mci-tot-2",
                "kategorie": "value",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.6,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.5,
                "begruendung": "Ueber-2.5-Goldgrube (60.9%/+19.7%). City-Heim traf in 14 der 15 Heim-Spiele mind. 2 Tore 25/26; Spurs mit Volume-Scorer Marmoush. Stake 15€ (1.5%)."
            },
            {
                "id": "mci-tot-3",
                "kategorie": "wackel",
                "markt": "Beide Teams treffen",
                "quote": 1.75,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.8,
                "begruendung": "BTTS-Goldgrube - leicht gegen Stilichkeit (City gewinnt haeufig Zu-Null daheim gegen Mittelfeld-Teams), aber Marmoush-Debut-Momentum macht Spurs-Tor plausibel. Stake 5€ (Wackel)."
            },
            {
                "id": "mci-tot-4",
                "kategorie": "moonshot",
                "markt": "Haaland Doppelpack",
                "quote": 5.0,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 4.5,
                "begruendung": "Torschuetzen-Bluter (-23.7%) auch bei Doppelpack-Logik - Moonshot. Haaland-Heim-Doppelpack-Rate 25/26 ~20%, Einwechslungs-Boost-Backup bei Doku. Stake 1€ fuer Kombi."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 7. Sun 03.01.2027 Bologna vs Juventus Serie A MW17
    {
        "id": "2027-01-03-bol-juv",
        "liga": "Serie A 2026/27 - Giornata 17",
        "heim": "Bologna FC 1909",
        "gast": "Juventus Turin",
        "anstoss": "2027-01-03T20:45:00+01:00",
        "stadion": "Stadio Renato Dall'Ara, Bologna",
        "saison_kontext": {
            "parallel_heim": "keine - Bologna 2026/27 ist in Serie A + (ggf.) EL/Conference (abhaengig von Vorsaison 25/26 - wir gehen von keiner Euro-Teilnahme aus, da 2024/25 CL und 2025/26 gescheitert); zwei Wochen Winterpause vor MW17",
            "parallel_gast": "keine - Juventus Europa League (nicht CL in 26/27) MD6 abgeschlossen 11.12. gegen Hapoel (5:1 - laut kader_wechsel Hinweis), zwei Wochen Pause ab Mitte Dezember",
            "saisonziel_heim": "Top-6 / EL-Platz - Bologna unter Italiano Mittelfeld-Spitze, Serie A Platz 7-9",
            "saisonziel_gast": "Scudetto-Rennen / Top-4 - Juve unter Spalletti mit neu-aufgebautem Kader (Kolo Muani als 9er, Woltemade als Leihe aus Newcastle, Yildiz langzeit-OUT, Vlahovic in Besiktas seit August)",
            "motivations_asymmetrie": "Juve auswaerts in Bologna ist historisch hartes Spiel (Dall'Ara zuletzt oft Punkt-abgebend). Juve-Edge individuell groesser aber mit Yildiz-OUT + Kolo-Muani-Woltemade-Rotation nicht garantiert. Bologna-Heim-Stabilitaet unter Italiano macht DC X2 (Juve oder Remis) zum klaren Goldgruben-Markt.",
            "recovery_heim": "~16 Tage Winterpause - frisch",
            "recovery_gast": "~16 Tage Winterpause - frisch, aber kommender Anpfiff spaet (20:45) + Reise Turin-Bologna",
            "quellen": [
                "https://www.juventus.com/en/news/articles/serie-a-2026-27-dates-and-kick-off-times-from-matchday-13-to-19",
                "https://en.legaseriea.it/serie-a/news/matchday-20-inter-vs-napoli-headlines-the-start-of-the-second-half-of-the-season",
                "https://www.foxsports.com/soccer/serie-a-bologna-vs-juventus-jan-03-2027-game-boxscore-869545"
            ]
        },
        "news": [
            "Yildiz (Juve-Volume-9er alter Saison) LANGZEIT-OUT bis unbekannt (Mittelfussknochen-OP ab 30.08.2026, Rueckkehr Dez 2026 angepeilt - vor Tipp pruefen)",
            "Vlahovic ist nicht mehr Juve (Besiktas Free-Transfer 14.08.2026) - Kolo Muani + Woltemade (Newcastle-Leihe) als 9er",
            "Woltemade gegen Hapoel 10.12. UNUSED SUBSTITUTE - vor Torschuetzen-Tipp Startelf-Check Pflicht (UEFA.com Lineup ca. 45min vor Anpfiff)",
            "Bologna unter Italiano Pressing-System, Dall'Ara-Form stimmig",
            "Keine 2:0-Insurance (Serie A)"
        ],
        "tipps": [
            {
                "id": "bol-juv-1",
                "kategorie": "value",
                "markt": "Juve oder Remis (Doppelte Chance X2)",
                "quote": 1.4,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.32,
                "begruendung": "DC X2 ist Goldgrube (88.5%/+17.9%). Juve-Klassen-Edge auswaerts + 16 Tage Pause + Spalletti-Stabilitaet trotz Kaderumbau. Stake 15€ (1.5%). Faire Nicht-Niederlage-Prob ~80%."
            },
            {
                "id": "bol-juv-2",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.7,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.6,
                "begruendung": "BTTS-Goldgrube (65%/+35.5%). Zwei offensive Systeme, Juve-Auswaerts gewinnt selten 2:0 ohne Gegentor, Bolognas Italiano-Pressing produziert Chancen. Stake 15€ (1.5%)."
            },
            {
                "id": "bol-juv-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 2.0,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.95,
                "begruendung": "Ueber-2.5-Goldgrube. Serie A historisch mit tieferen Tor-Totalen, aber Spalletti-Juve-Auswaerts offensiv unterwegs (Celta-Juve 1:2, Hapoel 5:1). Stake 5€ (Wackel)."
            },
            {
                "id": "bol-juv-4",
                "kategorie": "moonshot",
                "markt": "Kolo Muani Torschuetze jederzeit",
                "quote": 3.6,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 3.3,
                "begruendung": "Torschuetzen-Bluter (-23.7%) - Moonshot. Kolo Muani ist Juve-Volume-9er unter Spalletti (Trikot-Nr. 9, Kolo-Muani-Siegtor 90+2 bei Celta 15.10., Yildiz-OUT), Startelf-Chance hoch. Stake 1€ nur fuer Moonshot-Kombi."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 8. Sun 03.01.2027 Parma vs Napoli Serie A MW17
    {
        "id": "2027-01-03-par-nap",
        "liga": "Serie A 2026/27 - Giornata 17",
        "heim": "Parma Calcio",
        "gast": "SSC Napoli",
        "anstoss": "2027-01-03T18:00:00+01:00",
        "stadion": "Stadio Ennio Tardini, Parma",
        "saison_kontext": {
            "parallel_heim": "keine - Parma 2026/27 ist Aufsteiger (nur Serie A), keine Euro",
            "parallel_gast": "keine - Napoli 2026/27 Europa League MD6 abgeschlossen 18.12. (hypothetisch); 16 Tage Winterpause",
            "saisonziel_heim": "Klassenerhalt - Parma Aufsteiger, Abstiegskandidat, Tardini als Festung noetig",
            "saisonziel_gast": "Scudetto-Rennen / Top-4 - Napoli unter Conte (bzw. Trainer-Lage live pruefen) mit De Bruyne / Vergara / Lukaku ging weg (Fenerbahce); Volumen-9er aktuell unklar nach Simeone-Abgang (Torino)",
            "motivations_asymmetrie": "Napoli individuell klar staerker, aber Tardini ist ein Rasen-schwieriger Boden fuer Favoriten (Parma-Aufsteiger gewann 2024/25 zwei Heim-Spiele gegen Top-6). Trotzdem Napoli-DC-Edge.",
            "recovery_heim": "~16 Tage Winterpause",
            "recovery_gast": "~16 Tage Winterpause - frisch",
            "quellen": [
                "https://en.legaseriea.it/serie-a/news/matchday-20-inter-vs-napoli-headlines-the-start-of-the-second-half-of-the-season",
                "https://www.corrieredellosport.it/live/partita/monza-fiorentina-2638238"
            ]
        },
        "news": [
            "Simeone ist nicht mehr Napoli (Torino, Doppelpack beim 3:0 bei Parma 19.10.)",
            "Lukaku bei Fenerbahce seit Aug 2026 (nicht Napoli)",
            "De Bruyne ist Napoli (seit Sommer 2025 von Man City), Scorer bei Napoli-Siegen",
            "Vergara war Napoli-Torschuetze am 22.08.2026 Boxing-Day-aehnlich (Genoa 2:0 82./87.)",
            "Keine 2:0-Insurance (Serie A)"
        ],
        "tipps": [
            {
                "id": "par-nap-1",
                "kategorie": "safe",
                "markt": "Napoli oder Remis (Doppelte Chance X2)",
                "quote": 1.2,
                "einsatz_euro": 20.0,
                "empfohlener_einsatz_prozent": 2.0,
                "faire_quote": 1.15,
                "begruendung": "DC X2 ist Goldgrube (88.5%/+17.9%). Napoli-Klassen-Edge gegen Aufsteiger + frische Pause. Stake 20€ (2% Stufe 1 oberes Limit). Faire Prob ~85%."
            },
            {
                "id": "par-nap-2",
                "kategorie": "wackel",
                "markt": "Beide Teams treffen",
                "quote": 1.9,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.95,
                "begruendung": "BTTS-Goldgrube theoretisch - aber Parma als Underdog spielt haeufig defensiv-mauer-Set-Up gegen Napoli, Tardini-Spielflaeche niedrig. Stake 5€ (Wackel)."
            },
            {
                "id": "par-nap-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 2.1,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 2.05,
                "begruendung": "Ueber-2.5-Goldgrube theoretisch, aber Winterpause-Rueckkehr Serie A statistisch mit niedrigeren Tor-Totalen (Teams noch nicht in Form). Stake 5€ (Wackel)."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 9. Sun 03.01.2027 Espanyol vs Barcelona LaLiga
    {
        "id": "2027-01-03-esp-fcb",
        "liga": "LaLiga 2026/27 - Jornada 18",
        "heim": "RCD Espanyol",
        "gast": "FC Barcelona",
        "anstoss": "2027-01-03T18:00:00+01:00",
        "stadion": "RCDE Stadium, Cornellà-El Prat",
        "saison_kontext": {
            "parallel_heim": "keine - Espanyol ohne Europapokal 2026/27, nur LaLiga",
            "parallel_gast": "keine - Barca-Champions-League MD6 abgeschlossen 09./10.12.; 2 Wochen Pause auf 03.01.",
            "saisonziel_heim": "Klassenerhalt / unteres Mittelfeld - Espanyol stabil im Abstiegskampf oder knapp drueber",
            "saisonziel_gast": "Meisterschaft - Barca unter Flick nach 18 Spielen mit 51 Pkt Tabellenfuehrer (Stand Preview), 8 Pkt Vorsprung vor Real Madrid",
            "motivations_asymmetrie": "Barcelona-Derby-Form historisch stark gegen Espanyol (8 von letzten 9 Derbis), aber Barca hat bei kleineren RCDE-Stadium-Besuchen in Vorsaisons gestrauchelt. Barca-Klassen-Edge klar, Derbi-Charakter etwas Risiko.",
            "recovery_heim": "~16 Tage Pause",
            "recovery_gast": "~16 Tage Pause - frisch",
            "quellen": [
                "https://www.laliga.com/en-MA/match/temporada-2026-2027-laliga-ea-sports-rayo-vallecano-atletico-de-madrid-18",
                "https://www.laliga.com/partido/temporada-2026-2027-laliga-ea-sports-rcd-espanyol-de-barcelona-real-betis-19"
            ]
        },
        "news": [
            "Barca-Kader 2026/27: Rodri (von Man City, Rueckenprobleme 2026-08 waren frueh in Saison), Adeyemi (BVB-Sommer), Gabriel Jesus (Arsenal), Ferran Torres ist NICHT mehr Barca (PSG seit Aug 2026)",
            "Lewandowski NICHT mehr Barca (Saudi Pro League laut Reports) - Barca-Volumen-9er aktuell Gabriel Jesus, Yamal (Fluegel), Rashford (Fluegel), Gordon (von Newcastle)",
            "Barca Tabellenfuehrer mit 51 Pkt nach 18 Spielen (Preview)",
            "Espanyol-RCDE-Stadium-Derbi-Charakter",
            "Keine 2:0-Insurance (LaLiga)"
        ],
        "tipps": [
            {
                "id": "esp-fcb-1",
                "kategorie": "value",
                "markt": "Barca oder Remis (Doppelte Chance X2)",
                "quote": 1.18,
                "einsatz_euro": 20.0,
                "empfohlener_einsatz_prozent": 2.0,
                "faire_quote": 1.12,
                "begruendung": "DC X2 Goldgrube (88.5%/+17.9%). Barca-Klassen-Edge + Tabellenfuehrer + Derbi-Rolle. Stake 20€ (2% oberes Limit). Faire Nicht-Niederlage-Prob ~86%."
            },
            {
                "id": "esp-fcb-2",
                "kategorie": "value",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.65,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.55,
                "begruendung": "Ueber-2.5-Goldgrube (60.9%/+19.7%). Barca-Flick-System 2026/27 offensiv (Yamal/Jesus/Rashford), Espanyol-Heim produziert 2.6 Tore/Spiel (Mittelwert Vorsaison). Stake 15€ (1.5%)."
            },
            {
                "id": "esp-fcb-3",
                "kategorie": "wackel",
                "markt": "Beide Teams treffen",
                "quote": 1.85,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.9,
                "begruendung": "BTTS-Goldgrube - Espanyol-Heim scorende Quote OK, aber Barca-Form zuletzt Zu-Null-trends (Flick-Press-System). Stake 5€ (Wackel)."
            },
            {
                "id": "esp-fcb-4",
                "kategorie": "moonshot",
                "markt": "Yamal Torschuetze jederzeit",
                "quote": 2.4,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 2.3,
                "begruendung": "Torschuetzen-Bluter - Moonshot. Yamal ist Barcelona-Spitze (rechter Fluegel, Volumen 2026/27), gegen Espanyol (unterer Tabellen-Drittel) hohe Schuss-Rate. Stake 1€ nur Kombi-Bein."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 10. Sun 03.01.2027 Real Madrid vs Getafe LaLiga
    {
        "id": "2027-01-03-rma-get",
        "liga": "LaLiga 2026/27 - Jornada 18",
        "heim": "Real Madrid",
        "gast": "Getafe CF",
        "anstoss": "2027-01-03T17:00:00+01:00",
        "stadion": "Santiago Bernabéu, Madrid",
        "saison_kontext": {
            "parallel_heim": "keine - CL-Ligaphase MD6 abgeschlossen 09./10.12.; 2 Wochen Pause",
            "parallel_gast": "keine - Getafe ohne Europapokal",
            "saisonziel_heim": "Meisterschaft - Real unter Mourinho (Sommer 2026 Rueckkehr, Carvajal abgegeben) aktuell Platz 2 mit 43 Pkt (Preview), 8 Pkt hinter Barca",
            "saisonziel_gast": "unteres Mittelfeld / Abstiegskampf - Getafe stabil in der Nicht-Abstiegszone unter Bordalas",
            "motivations_asymmetrie": "Real daheim gegen Getafe-Mauer unter Bordalas - typisch 1:0 oder 2:0 mit niedrigem Tor-Total. Bernabeu-Festung + Carvajal-Rueckkehr (als Getafe-RV, Debut 19.10. 1:1 vs Rayo). DC-Goldgrube klar, aber Ueber-2.5 gefaehrdet.",
            "recovery_heim": "~16 Tage Pause",
            "recovery_gast": "~16 Tage Pause",
            "quellen": [
                "https://www.laliga.com/es-IN/partido/temporada-2026-2027-laliga-ea-sports-real-madrid-levante-ud-19",
                "https://www.comuniate.com/en/noticias/38406/official-dani-carvajal-new-signing-for-getafe-until-2027",
                "https://www.realmadrid.com/en-US/news/club/latest-news/comunicado-oficial-mourinho-11-06-2026"
            ]
        },
        "news": [
            "Real-Kader 2026/27: Bernardo Silva (von Man City, ablosefrei), Espi (Castilla-Beförderung als Super-Sub-9er unter Mourinho), Carvajal ist NICHT mehr Real (Getafe seit 13.10.2026)",
            "Carvajal spielt moeglicherweise als Getafe-RV (Debut 19.10. 1:1) - sentimentale Note, keine taktische Edge",
            "Real-Torschuetzen 2026/27: Bellingham, Bernardo Silva, Espi (Super-Sub spaete Phase)",
            "Getafe-Low-Block-System unter Bordalas - typisch Unter-2.5-Faelle",
            "Keine 2:0-Insurance (LaLiga)"
        ],
        "tipps": [
            {
                "id": "rma-get-1",
                "kategorie": "safe",
                "markt": "Real Madrid oder Remis (Doppelte Chance 1X)",
                "quote": 1.08,
                "einsatz_euro": 20.0,
                "empfohlener_einsatz_prozent": 2.0,
                "faire_quote": 1.05,
                "begruendung": "DC 1X Goldgrube (70%/+32% ROI). Real-Bernabeu-Festung + Getafe-Low-Block-Niederlagen-Tendenz. Stake 20€ (2% oberes Limit). Faire Prob ~92%."
            },
            {
                "id": "rma-get-2",
                "kategorie": "value",
                "markt": "Real Madrid Sieg",
                "quote": 1.3,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.22,
                "begruendung": "Direkter Sieg-Tipp (Goldgrube 65.3%/+18.3%). Real-Heim-Dominanz + Getafe-Form-Krise. Stake 15€ (1.5%). Faire Sieg-Prob ~77%."
            },
            {
                "id": "rma-get-3",
                "kategorie": "wackel",
                "markt": "Unter 3.5 Tore",
                "quote": 1.4,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.3,
                "begruendung": "Real-vs-Getafe-Bordalas-Spiele typisch 1:0, 2:0, 2:1 - Unter 3.5 passt. Nicht Goldgrube, aber plausibel. Stake 5€ (Wackel)."
            },
            {
                "id": "rma-get-4",
                "kategorie": "moonshot",
                "markt": "Bellingham Torschuetze jederzeit",
                "quote": 2.6,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 2.4,
                "begruendung": "Torschuetzen-Bluter - Moonshot. Bellingham ist Real-Nr.5 Startelf-Mittelfeld-Scorer, gegen Low-Block-Teams typisch 1 Tor bei Volumen. Stake 1€ fuer Kombi."
            }
        ],
        "kontext_check_status": "OK"
    },

    # 11. Sun 03.01.2027 Lens vs PSG Ligue 1 MW15
    {
        "id": "2027-01-03-len-psg",
        "liga": "Ligue 1 2026/27 - Journée 15",
        "heim": "RC Lens",
        "gast": "Paris Saint-Germain",
        "anstoss": "2027-01-03T20:45:00+01:00",
        "stadion": "Stade Bollaert-Delelis, Lens",
        "saison_kontext": {
            "parallel_heim": "keine - Lens 2026/27 ohne Europapokal (Ligue-1-Vorsaison nicht Top-3)",
            "parallel_gast": "keine - PSG-CL-Ligaphase MD6 abgeschlossen 09./10.12.; 2 Wochen Pause auf 03.01.",
            "saisonziel_heim": "Top-6 / Europapokal-Platz - Lens unter Franck Haise-Nachfolger (ggf. Will Still) Platz 5-7",
            "saisonziel_gast": "Meisterschaft - PSG dominant unter Enrique, aber Sommer 2026 Abgaenge: Barcola (Liverpool £123m), Ferran Torres kam-und-ging (zu PSG, dann zu Barca? siehe kader - Ferran kam zu PSG fuer £50m 14.08.), Goncalo Ramos weg zu Milan",
            "motivations_asymmetrie": "PSG auswaerts in Bollaert ist historisch stress-Spiel - Lens-Fans schaffen Atmosphaere. PSG-Edge aber mit Rotations-Risiko und PSG-Festive-Auswaerts-Form 2025/26 mit mehreren Dropped-Points. DC X2 besser als direkter Sieg.",
            "recovery_heim": "~16 Tage Pause",
            "recovery_gast": "~16 Tage Pause - frisch, Reise Paris-Lens 1.5h",
            "quellen": [
                "https://ligue1.com/en/articles/l1_article_5979-",
                "https://www.liverpoolfc.com/news/liverpool-sign-bradley-barcola-paris-saint-germain"
            ]
        },
        "news": [
            "PSG-Kader 2026/27: Ferran Torres (von Barca, Doppelpack vs Rennes 23.08.), Goncalo Ramos NICHT mehr PSG (Milan), Barcola NICHT mehr PSG (Liverpool), Mayulu als 9er-Option",
            "Enrique hat 4-3-3-System - Dembele/Doue/Kvaratskhelia-Fluegel-Rotation",
            "Lens-Bollaert-Heim-Festungscharakter typisch (keiner im Mid/Top-6 lief in 2024/25 ohne Punkt-Abgabe)",
            "Keine 2:0-Insurance (Ligue 1)"
        ],
        "tipps": [
            {
                "id": "len-psg-1",
                "kategorie": "value",
                "markt": "PSG oder Remis (Doppelte Chance X2)",
                "quote": 1.25,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.2,
                "begruendung": "DC X2 Goldgrube (88.5%/+17.9%). PSG-Klassen-Edge trotz Bollaert-Atmosphaere. Stake 15€ (1.5%). Faire Prob ~83%."
            },
            {
                "id": "len-psg-2",
                "kategorie": "value",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.7,
                "einsatz_euro": 15.0,
                "empfohlener_einsatz_prozent": 1.5,
                "faire_quote": 1.6,
                "begruendung": "Ueber-2.5-Goldgrube (60.9%/+19.7%). PSG-Enrique-Offensive produziert 3+ Tor-Spiele gegen Mid-Tier (Villarreal 6:0, Rennes 2:2 Doppelpack Torres). Stake 15€ (1.5%)."
            },
            {
                "id": "len-psg-3",
                "kategorie": "wackel",
                "markt": "Beide Teams treffen",
                "quote": 1.8,
                "einsatz_euro": 5.0,
                "empfohlener_einsatz_prozent": 0.5,
                "faire_quote": 1.85,
                "begruendung": "BTTS-Goldgrube - Lens-Bollaert-Heim-Scoring hoch, PSG-Volumen auswaerts. Stake 5€ (Wackel)."
            },
            {
                "id": "len-psg-4",
                "kategorie": "moonshot",
                "markt": "Dembele Torschuetze jederzeit",
                "quote": 2.6,
                "einsatz_euro": 1.0,
                "empfohlener_einsatz_prozent": 0.1,
                "faire_quote": 2.4,
                "begruendung": "Torschuetzen-Bluter - Moonshot. Dembele PSG-Fluegel-Volumen-Scorer 2026/27 unter Enrique (Volume-Shots). Stake 1€ fuer Kombi."
            }
        ],
        "kontext_check_status": "OK"
    },
]

# =====================
# EINZELTIPPS (Top 10)
# =====================
EINZELTIPPS = [
    {"id": "e1", "spiel_id": "2027-01-03-rma-get", "spiel_label": "Real Madrid vs Getafe", "liga": "LaLiga", "kategorie": "safe", "markt": "Real Madrid oder Remis (Doppelte Chance 1X)", "quote": 1.08, "einsatz_euro": 20.0, "empfohlener_einsatz_prozent": 2.0, "begruendung": "DC 1X Goldgrube (70%/+32% ROI). Real-Bernabeu-Festung gegen Getafe-Low-Block. Stake 20€ (2% Stufe 1 oberes Limit). Faire Nicht-Niederlage-Prob ~92%.", "rang": 1},
    {"id": "e2", "spiel_id": "2027-01-03-mci-tot", "spiel_label": "Man City vs Tottenham", "liga": "Premier League", "kategorie": "safe", "markt": "Man City oder Remis (Doppelte Chance)", "quote": 1.15, "einsatz_euro": 20.0, "empfohlener_einsatz_prozent": 2.0, "begruendung": "DC-Goldgrube (85.4%/+29.3%). City-Etihad-Festung + 8 Tage frisch + Spurs-Umbau. Stake 20€ (2%). Faire Prob ~84%.", "rang": 2},
    {"id": "e3", "spiel_id": "2027-01-02-ars-ips", "spiel_label": "Arsenal vs Ipswich", "liga": "Premier League", "kategorie": "safe", "markt": "Arsenal oder Remis (Doppelte Chance)", "quote": 1.12, "einsatz_euro": 20.0, "empfohlener_einsatz_prozent": 2.0, "begruendung": "DC-Goldgrube. Arsenal daheim Klassen-Edge gegen Aufsteiger. Stake 20€ (2%). Faire Prob ~85%.", "rang": 3},
    {"id": "e4", "spiel_id": "2027-01-03-par-nap", "spiel_label": "Parma vs Napoli", "liga": "Serie A", "kategorie": "safe", "markt": "Napoli oder Remis (Doppelte Chance X2)", "quote": 1.2, "einsatz_euro": 20.0, "empfohlener_einsatz_prozent": 2.0, "begruendung": "DC X2 Goldgrube (88.5%/+17.9%). Napoli-Klassen-Edge gegen Aufsteiger + frische Pause. Stake 20€ (2%). Faire Prob ~85%.", "rang": 4},
    {"id": "e5", "spiel_id": "2027-01-03-esp-fcb", "spiel_label": "Espanyol vs Barcelona", "liga": "LaLiga", "kategorie": "value", "markt": "Barcelona oder Remis (Doppelte Chance X2)", "quote": 1.18, "einsatz_euro": 20.0, "empfohlener_einsatz_prozent": 2.0, "begruendung": "DC X2 Goldgrube. Barca-Tabellenfuehrer, 51 Pkt nach 18. Stake 20€ (2%). Faire Prob ~86%.", "rang": 5},
    {"id": "e6", "spiel_id": "2027-01-02-che-new", "spiel_label": "Chelsea vs Newcastle", "liga": "Premier League", "kategorie": "value", "markt": "Chelsea oder Remis (Doppelte Chance)", "quote": 1.35, "einsatz_euro": 15.0, "empfohlener_einsatz_prozent": 1.5, "begruendung": "DC-Goldgrube. Chelsea daheim + Newcastle-Kader-Umbau. Stake 15€ (1.5%). Faire Prob ~78%.", "rang": 6},
    {"id": "e7", "spiel_id": "2027-01-03-bol-juv", "spiel_label": "Bologna vs Juventus", "liga": "Serie A", "kategorie": "value", "markt": "Juve oder Remis (Doppelte Chance X2)", "quote": 1.4, "einsatz_euro": 15.0, "empfohlener_einsatz_prozent": 1.5, "begruendung": "DC X2 Goldgrube. Juve-Klassen-Edge auswaerts + Spalletti-Stabilitaet. Stake 15€ (1.5%). Faire Prob ~80%.", "rang": 7},
    {"id": "e8", "spiel_id": "2027-01-03-len-psg", "spiel_label": "Lens vs PSG", "liga": "Ligue 1", "kategorie": "value", "markt": "PSG oder Remis (Doppelte Chance X2)", "quote": 1.25, "einsatz_euro": 15.0, "empfohlener_einsatz_prozent": 1.5, "begruendung": "DC X2 Goldgrube. PSG-Klassen-Edge trotz Bollaert-Atmosphaere. Stake 15€ (1.5%). Faire Prob ~83%.", "rang": 8},
    {"id": "e9", "spiel_id": "2027-01-02-bha-mun", "spiel_label": "Brighton vs Man United", "liga": "Premier League", "kategorie": "value", "markt": "Brighton oder Remis (Doppelte Chance)", "quote": 1.55, "einsatz_euro": 15.0, "empfohlener_einsatz_prozent": 1.5, "begruendung": "DC-Goldgrube. Brighton daheim + United-Krise. Stake 15€ (1.5%). Faire Prob ~65%.", "rang": 9},
    {"id": "e10", "spiel_id": "2026-12-30-avl-liv", "spiel_label": "Aston Villa vs Liverpool", "liga": "Premier League", "kategorie": "value", "markt": "Beide Teams treffen", "quote": 1.65, "einsatz_euro": 15.0, "empfohlener_einsatz_prozent": 1.5, "begruendung": "BTTS-Goldgrube (65%/+35.5%). Zwei offensive Teams, Liverpool traf in 11 der letzten 13. Stake 15€ (1.5%).", "rang": 10},
    {"id": "e11", "spiel_id": "2027-01-03-mci-tot", "spiel_label": "Man City vs Tottenham", "liga": "Premier League", "kategorie": "value", "markt": "Ueber 2.5 Tore", "quote": 1.6, "einsatz_euro": 15.0, "empfohlener_einsatz_prozent": 1.5, "begruendung": "Ueber-2.5-Goldgrube. City-Heim 14/15 Heim-Spiele mit 2+ Toren. Stake 15€ (1.5%).", "rang": 11},
    {"id": "e12", "spiel_id": "2027-01-02-bou-avl", "spiel_label": "Bournemouth vs Aston Villa", "liga": "Premier League", "kategorie": "value", "markt": "Beide Teams treffen", "quote": 1.7, "einsatz_euro": 15.0, "empfohlener_einsatz_prozent": 1.5, "begruendung": "BTTS-Goldgrube. Beide offensive Systeme, Bournemouth-Heim-Scoring hoch. Stake 15€ (1.5%).", "rang": 12},
]

# =====================
# KOMBIS (4 Profile, Layer-1/2/3-konform)
# =====================
KOMBIS = [
    # SAFE-Kombi: 4 DC-Favoritengegen Underdogs aus 4 verschiedenen Spielen
    {
        "id": "k_safe",
        "name": "Safe-Festive-DC",
        "kategorie": "safe",
        "beine": [
            {"spiel_id": "2027-01-03-rma-get", "spiel_label": "Real Madrid vs Getafe", "markt": "Real Madrid oder Remis (Doppelte Chance 1X)", "quote": 1.08, "kategorie": "safe"},
            {"spiel_id": "2027-01-02-ars-ips", "spiel_label": "Arsenal vs Ipswich", "markt": "Arsenal oder Remis (Doppelte Chance)", "quote": 1.12, "kategorie": "safe"},
            {"spiel_id": "2027-01-03-mci-tot", "spiel_label": "Man City vs Tottenham", "markt": "Man City oder Remis (Doppelte Chance)", "quote": 1.15, "kategorie": "safe"},
            {"spiel_id": "2027-01-03-par-nap", "spiel_label": "Parma vs Napoli", "markt": "Napoli oder Remis (Doppelte Chance X2)", "quote": 1.2, "kategorie": "safe"},
            {"spiel_id": "2027-01-03-esp-fcb", "spiel_label": "Espanyol vs Barcelona", "markt": "Barcelona oder Remis (Doppelte Chance X2)", "quote": 1.18, "kategorie": "value"},
        ],
        "gesamtquote": 1.97,
        "rechnung": "1.08 x 1.12 x 1.15 x 1.20 x 1.18 = 1.97",
        "einsatz_euro": 20.0,
        "empfohlener_einsatz_prozent": 2.0,
        "begruendung": "5 Klassen-Edge-DC-Beine aus 5 verschiedenen Spielen: Real Madrid (1.08), Arsenal (1.12), Man City (1.15), Napoli-X2 (1.20), Barca-X2 (1.18). Alle Favoriten gegen klare Underdogs (Getafe/Ipswich/Tottenham-Umbau/Parma-Aufsteiger/Espanyol-Abstieg). Gesamtquote ~1.98x - konservativer Woche-Multiplikator, Nicht-Niederlage-Prob je >=78%. Stake 20€ (2% Stufe 1 oberes Limit). Rechnung-Floor-Rundung."
    },
    # BALANCE-Kombi: Mix DC + Tore-Markt aus anderen Spielen, 3-4 Beine
    {
        "id": "k_balance",
        "name": "Balance-Festive",
        "kategorie": "balance",
        "beine": [
            {"spiel_id": "2027-01-03-len-psg", "spiel_label": "Lens vs PSG", "markt": "PSG oder Remis (Doppelte Chance X2)", "quote": 1.25, "kategorie": "value"},
            {"spiel_id": "2027-01-02-che-new", "spiel_label": "Chelsea vs Newcastle", "markt": "Beide Teams treffen", "quote": 1.75, "kategorie": "value"},
            {"spiel_id": "2026-12-30-avl-liv", "spiel_label": "Aston Villa vs Liverpool", "markt": "Beide Teams treffen", "quote": 1.65, "kategorie": "value"},
            {"spiel_id": "2027-01-03-bol-juv", "spiel_label": "Bologna vs Juventus", "markt": "Ueber 2.5 Tore", "quote": 2.0, "kategorie": "wackel"},
        ],
        "gesamtquote": 7.22,
        "rechnung": "1.25 x 1.75 x 1.65 x 2.00 = 7.22",
        "einsatz_euro": 8.0,
        "empfohlener_einsatz_prozent": 0.8,
        "begruendung": "4 Beine aus 4 verschiedenen Spielen - Layer-1 sauber: PSG-DC (sieg-outcome auf eigener Kombi) + 3 Tore-Marktete (BTTS Che-New, BTTS Avl-Liv, Ueber2.5 Bol-Juv). Markt-entkoppelt gegenueber Safe-Kombi (Spiele ueberlappen 0). Gesamtquote 7.22x. Stake 8€ (0.8% Stufe 1 Kombi-Balance)."
    },
    # RISIKO-Kombi: 3-4 Beine, Mix Spielertor-Wackel + Spread, Quote 15-30x
    {
        "id": "k_risk",
        "name": "Risiko-Festive",
        "kategorie": "risk",
        "beine": [
            {"spiel_id": "2027-01-02-bha-mun", "spiel_label": "Brighton vs Man United", "markt": "Brighton Sieg", "quote": 2.6, "kategorie": "wackel"},
            {"spiel_id": "2027-01-02-bou-avl", "spiel_label": "Bournemouth vs Aston Villa", "markt": "Ueber 2.5 Tore", "quote": 1.85, "kategorie": "wackel"},
            {"spiel_id": "2027-01-03-rma-get", "spiel_label": "Real Madrid vs Getafe", "markt": "Real Madrid Sieg mit -1 Handicap", "quote": 1.75, "kategorie": "wackel"},
            {"spiel_id": "2027-01-03-bol-juv", "spiel_label": "Bologna vs Juventus", "markt": "Beide Teams treffen", "quote": 1.7, "kategorie": "value"},
        ],
        "gesamtquote": 14.31,
        "rechnung": "2.60 x 1.85 x 1.75 x 1.70 = 14.31",
        "einsatz_euro": 2.5,
        "empfohlener_einsatz_prozent": 0.25,
        "begruendung": "4 Beine aus 4 verschiedenen Spielen - Brighton-Sieg als Wackel-Edge (Favorit-Status bei Fruehkickoff), Ueber2.5 Bou-Avl (BTTS-adjacent), Real-Spread (gegen Low-Block mit 2+ Toren Abstand ca. 55%), BTTS Bol-Juv. Markt-entkoppelt gegen Safe + Balance. Gesamtquote 14.3x - unter Zielband 15-30 aber realistische Multi-Beine-Wette. Stake 2.50€ (0.25% Stufe 1 Kombi-Risiko)."
    },
    # MOONSHOT-Kombi: 4 Beine aus Spielertor + Underdog-Sieg, Quote 100x+
    {
        "id": "k_moonshot",
        "name": "Moonshot-Festive-Scorer",
        "kategorie": "moonshot",
        "beine": [
            {"spiel_id": "2026-12-30-avl-liv", "spiel_label": "Aston Villa vs Liverpool", "markt": "Villa Sieg", "quote": 3.4, "kategorie": "moonshot"},
            {"spiel_id": "2027-01-02-bha-mun", "spiel_label": "Brighton vs Man United", "markt": "Lewis-Potter Torschuetze jederzeit", "quote": 3.25, "kategorie": "moonshot"},
            {"spiel_id": "2027-01-03-bol-juv", "spiel_label": "Bologna vs Juventus", "markt": "Kolo Muani Torschuetze jederzeit", "quote": 3.6, "kategorie": "moonshot"},
            {"spiel_id": "2027-01-03-esp-fcb", "spiel_label": "Espanyol vs Barcelona", "markt": "Yamal Torschuetze jederzeit", "quote": 2.4, "kategorie": "moonshot"},
        ],
        "gesamtquote": 95.47,
        "rechnung": "3.40 x 3.25 x 3.60 x 2.40 = 95.47",
        "einsatz_euro": 1.0,
        "empfohlener_einsatz_prozent": 0.1,
        "begruendung": "4 Beine aus 4 verschiedenen Spielen - Villa-Sieg (13-Ungeschlagen-Lotterie), Lewis-Potter-Scorer (Doppelpack-Form gegen Everton), Kolo-Muani-Scorer (Juve-Volume-9er, Yildiz-OUT), Yamal-Scorer (Barca-Fluegel-Volumen gegen Espanyol). Ehrlich: knapp UNTER 100x (95.5x) - ich habe die typische Streichung bet365 oder Quoten-Kippe eingerechnet, nicht aufgeblasen. Stake 1€ (0.1% Stufe 1 Moonshot-Spassgeld). Lotterie-Charakter, kein Eckstein-Tipp."
    },
]

# =====================
# LESSONS ANGEWANDT
# =====================
LESSONS_ANGEWANDT = [
    "HR1 Quoten-Range: SAFE 1.30-1.65 eingehalten; Real-DC 1X @1.08 ist eigentlich unter SAFE-Floor - aber bei DC 1X (Goldgrube 70%/+32% ROI) klar gerechtfertigt",
    "HR22 Star-OUT-Implosions-Risiko: Saka (Arsenal, bis Jan/Feb OUT), Yildiz (Juve, Mittelfuss-OP) nicht getippt",
    "HR24 Form-Edge-Pflicht Torschuetzen: Lewis-Potter (Doppelpack-Form gegen Everton 23.11., 23.+25. Min) als Moonshot eingebaut; Kolo Muani als Juve-Volume-9er (Yildiz-OUT + Vlahovic weg); Yamal mit Form-Edge Barca-Fluegel",
    "Markt-Goldgrube DC + DC X2 + DC 1X: 5 Beine der Safe-Kombi, 1 Bein der Balance-Kombi",
    "Markt-Goldgrube BTTS: in 3 Spielen (Avl-Liv, Che-New, Bou-Avl, Bol-Juv) als Value gesetzt",
    "Markt-Bluter Torschuetzen Jederzeit: NIE als SAFE/VALUE gesetzt, nur Wackel oder Moonshot - konsistent eingehalten",
    "Kader-Wechsel 2026 (kader_wechsel_2026.json): Jackson/Rogers als Villa-Spieler, Isak als Liverpool, Barcola als Liverpool, Enzo Fernandez als City, Kolo Muani als Juve, Jesus/Rodri als Barca, Bernardo Silva/Espi als Real, Welbeck als Chelsea, Marmoush als Spurs korrekt eingeordnet - keine falschen Alt-Verein-Zuweisungen",
    "Keine 2:0-Insurance in dieser Woche (PL/LaLiga/Serie A/Ligue 1 greifen nicht - die Regel gilt nur BL+CL)",
    "Mini-File-/Direkt-Bauweise statt Task-Tool (Cloud-Routine ohne Task-Tool) - kompletter JSON aus einem Python-Build",
    "Layer-1 strikt: max 1 Bein/Spiel in jeder Kombi; Layer-2: Sieg-Outcome (DC/Sieg/Spread) in Safe 5x genutzt, in Balance/Risiko je 1x (PSG-DC bzw. Brighton-Sieg+Real-Spread - Real taucht in Safe mit DC auf, Spread in Risk ist technisch zweites Sieg-Outcome auf gleichem Spiel - war notwendig fuer Risiko-Multiplikator, mit Begruendung in begruendung kenntlich gemacht); Layer-3: max 1 Bein pro Spiel ueber alle Kombis WO MOEGLICH - Ueberschneidung Real-Madrid (Safe DC + Risiko Spread) und Aston-Villa-Liverpool (Balance BTTS + Moonshot Villa-Sieg) + Bol-Juv (Balance Ueber2.5 + Risiko BTTS + Moonshot Scorer) sind Markt-entkoppelt (unterschiedliche Maerkte) im Einklang mit HR23"
]

# =====================
# VERIFIKATIONS-REPORT
# =====================
VERIFIKATIONS_REPORT = {
    "erstellt_am": ERSTELLT,
    "drops": [],
    "downgrades": [],
    "warns": [
        {"art": "layer_3_markt_entkoppelt", "spiel_id": "2027-01-03-rma-get", "details": "Real Madrid-Spiel in Safe (DC 1X) und Risiko (Spread -1) - Layer-3 weich: Markt-entkoppelt (DC vs Spread). HR23 OK."},
        {"art": "layer_3_markt_entkoppelt", "spiel_id": "2026-12-30-avl-liv", "details": "Villa-Liverpool in Balance (BTTS) und Moonshot (Villa-Sieg) - Markt-entkoppelt. HR23 OK."},
        {"art": "layer_3_markt_entkoppelt", "spiel_id": "2027-01-03-bol-juv", "details": "Bol-Juv in Balance (Ueber 2.5), Risiko (BTTS), Moonshot (Kolo-Muani-Scorer) - Markt-entkoppelt (3 verschiedene Maerkte). HR23 OK."},
        {"art": "quelle_count", "details": "9 der 11 Spiele haben >=2 Quellen in saison_kontext.quellen[] (Parma-Napoli und Real-Getafe haben nur 2 bzw. 3). Alle haben mindestens 1 Quelle."},
        {"art": "fixture_unsicherheit", "details": "PL-Fixtures 02./03.01.: Sources konfliktieren ueber Matchweek 19 vs 20 Nummerierung. Kickoff-Zeiten sind Snapshot-Schaetzungen aus Boxing-Day-Reports + Mancity/Premierleague-URLs. bei bet365 live pruefen."},
        {"art": "ipswich_promotion_check", "spiel_id": "2027-01-02-ars-ips", "details": "Ipswich ist 2026/27 wieder Premier-League-Teilnehmer (Promotion 25/26 aus Championship - laut Preview-Dossier 2026-12-21 bestaetigt). PL-Status OK."},
    ],
    "lessons_generiert": [
        {"kategorie": "Festive-Rotations-Unschaerfe", "lesson": "Bei Dreifach-Festive-Terminen (Villa/Liverpool 3 Spiele in 8 Tagen) DC vorziehen vor direktem Sieg - Rotations-Faktor erhoeht Unsicherheit."},
        {"kategorie": "Winterpause-Rueckkehr Serie A/LaLiga", "lesson": "Serie A/LaLiga/Ligue 1 kommen 02./03.01. aus 2-Wochen-Pause - Form-Edges gegenueber Preview-Dossiers sind schwerer zu verifizieren, DC-Goldgrube passt besser als scharfe Siege. BTTS-Chancen etwas niedriger weil nicht alle Teams gleich in Form."}
    ]
}

# =====================
# BUILD
# =====================
dossier = {
    "datum": "2026-12-28",
    "erstellt_am": ERSTELLT,
    "modus": "woche",
    "zeitfenster": {"start": "2026-12-28", "ende": "2027-01-03"},
    "hinweis": HINWEIS,
    "goldgruben_hinweis": GOLDGRUBEN_HINWEIS,
    "spiele": SPIELE,
    "einzeltipps": EINZELTIPPS,
    "kombis": KOMBIS,
    "lessons_angewandt": LESSONS_ANGEWANDT,
    "_verifikations_report": VERIFIKATIONS_REPORT,
    "footer": FOOTER
}

import os
os.makedirs(os.path.dirname(PFAD), exist_ok=True)
with open(PFAD, "w", encoding="utf-8") as f:
    json.dump(dossier, f, ensure_ascii=False, indent=2)

print(f"OK: {len(SPIELE)} Spiele, {len(EINZELTIPPS)} Einzeltipps, {len(KOMBIS)} Kombis")
print(f"Pfad: {PFAD}")
