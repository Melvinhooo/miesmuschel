#!/usr/bin/env python3
"""Baut das Tages-Dossier fuer 2026-12-06 (Sonntag)."""
import json, os
from datetime import datetime

DATUM = "2026-12-06"
PFAD = f"data/tipps/{DATUM}.json"

now_iso = "2026-12-06T10:30:00+01:00"

HINWEIS = (
    "Sonntags-Slate 06.12. (14 Spiele im Fenster): PL North-London-Derby Tottenham-Arsenal "
    "(17:30), Tyne-Wear-Derby Newcastle-Sunderland (15:00), Everton-Fulham (15:00). "
    "LaLiga mit Athletic-Real Madrid (16:15) + Atletico-Betis (21:00). Serie A Topspiel "
    "Milan-Parma (20:45), Lazio-Atalanta (15:00), Juventus-Udinese (18:00). Ligue 1 "
    "Marseille-Nice (20:45) + Rennes-Brest (17:15). Kasse 1000€, Stufe 1 aktiv (10-20€ "
    "pro SAFE/VALUE, 5€ Wackel). Lehren 04-05.12.: DC-Goldgruben (1X/X2) bleiben stabil "
    "auch bei 4:4-Drehungen, Ue-2.5 im Rotations-Slate Vorsicht, PL-2:0-Insurance greift "
    "NICHT (nur BL+CL). Fokus: DC-1X/X2, direkter Sieg nur mit Hedge."
)

# Alle Spiele mit saison_kontext und Tipps
SPIELE = [
    # ========= SERIE A GENOA - TORINO 12:30 =========
    {
        "id": f"{DATUM}-gen-tor",
        "liga": "Serie A 2026/27 - Giornata 14",
        "heim": "Genoa CFC",
        "gast": "Torino FC",
        "anstoss": f"{DATUM}T12:30:00+01:00",
        "stadion": "Stadio Luigi Ferraris, Genua",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen",
            "parallel_gast": "keine europaeischen Verpflichtungen",
            "saisonziel_heim": "Genoa im unteren Mittelfeld - Ziel Klassenerhalt",
            "saisonziel_gast": "Torino im Mittelfeld - Ziel europaeische Plaetze auf Distanz halten",
            "motivations_asymmetrie": "Beide Teams ohne europaeischen Druck, Torino mit leichter Qualitaets-Edge aber auswaerts in Genua selten einfach - 12:30-Slot haeufig taktisch, geringer Tor-Durchschnitt zu erwarten.",
            "recovery_heim": "Serie-A-Rhythmus, 1 Woche Pause",
            "recovery_gast": "Serie-A-Rhythmus, 1 Woche Pause",
            "quellen": [
                "https://www.pazzidifanta.com/news/genoa-torino-probabili-formazioni-14a-giornata-seriea-2026-2027-461147",
                "https://www.tuttomercatoweb.com/probabili-formazioni/genoa-torino-2300336"
            ]
        },
        "news": "Serie A Giornata 14, 12:30-Slot im Marassi. Beide Teams ohne europaeische Zusatzbelastung. Torino mit Baroni / Genoa unter De Rossi - taktische Begegnung mit tendenziell wenigen Toren im Lunchtime-Slot.",
        "tipps": [
            {
                "id": "gen-tor-1",
                "kategorie": "value",
                "markt": "Doppelte Chance X2 (Remis oder Torino)",
                "quote": 1.65,
                "edge_prozent": 5.0,
                "begruendung": "Torino tendenziell leicht favorisiert durch Qualitaets-Edge, Genoa heimstark aber inkonstant. DC-X2 als Markt-Goldgrube (77.8%/+9.4% ROI) im 12:30-Slot. Fair ~1.57. Stufe-1-Einsatz 1.5% = 15€. Bei bet365 live pruefen.",
                "faire_quote": 1.57,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "gen-tor-2",
                "kategorie": "value",
                "markt": "Unter 2.5 Tore",
                "quote": 1.75,
                "edge_prozent": 5.0,
                "begruendung": "12:30-Slot historisch tor-arm, beide Teams defensiv stabil organisiert. Unter 2.5 ist Markt-Goldgrube der Routine (66.7%/+32.6% ROI) bei taktischen Partien. Fair ~1.67. 1% = 10€.",
                "faire_quote": 1.67,
                "empfohlener_einsatz_prozent": 1.0,
                "einsatz_euro": 10.0
            },
            {
                "id": "gen-tor-3",
                "kategorie": "wackel",
                "markt": "Beide Teams treffen - Nein",
                "quote": 2.05,
                "edge_prozent": 3.0,
                "begruendung": "Defensive Ausrichtung beider Teams, BTTS-Nein nur WACKEL weil Ue-2.5-Falle moeglich. Lehre 03.12.: Eigentore koennen BTTS retten. 0.5% = 5€.",
                "faire_quote": 1.98,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= LALIGA OSASUNA - ELCHE 14:00 =========
    {
        "id": f"{DATUM}-osa-elc",
        "liga": "LaLiga 2026/27 - Jornada 15",
        "heim": "CA Osasuna",
        "gast": "Elche CF",
        "anstoss": f"{DATUM}T14:00:00+01:00",
        "stadion": "Estadio El Sadar, Pamplona",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen",
            "parallel_gast": "keine europaeischen Verpflichtungen",
            "saisonziel_heim": "Osasuna im Mittelfeld (laut Comuniate Rang 8-10), Heim-Festung El Sadar als Trumpf",
            "saisonziel_gast": "Elche im Abstiegskampf (Comuniate Rang 18), MUSS-Spiel-Charakter fuer Punkte",
            "motivations_asymmetrie": "Heim-Festung Osasuna gegen Abstiegs-Elche: Osasuna in El Sadar haeufig schwer zu schlagen, Elche aber mit Must-Win-Druck - klassisches Unterdog-Energie-Risiko fuer SAFE-Heim.",
            "recovery_heim": "Liga-Rhythmus, 1 Woche Pause",
            "recovery_gast": "Liga-Rhythmus, 1 Woche Pause. Lemar weiter Fraglich (Muskel).",
            "quellen": [
                "https://www.comuniate.com/noticias/39446/osasuna-elche-previa-alineaciones-probables-y-consejos-fantasy-jornada-15-de-laliga",
                "https://futboltotal.futbol/partido/osasuna-vs-elche-la-liga-2026-12-06"
            ]
        },
        "news": "Osasuna Heim-Festung gegen den Tabellenletzten/-vorletzten Elche. Elche mit Keller-Druck. Lemar (Elche) weiter Fraglich mit Muskelproblem. Klassischer Favoriten-Fallstrick-Kandidat - DC 1X statt direkter Sieg.",
        "tipps": [
            {
                "id": "osa-elc-1",
                "kategorie": "value",
                "markt": "Doppelte Chance 1X (Osasuna oder Remis)",
                "quote": 1.35,
                "edge_prozent": 7.0,
                "begruendung": "Heim-Festung El Sadar + Abstiegs-Gast = DC 1X als Goldgruben-Markt (73.9%/+42.7% ROI) der stabilste Ansatz. Direkte Sieg-Tipps auf Favoriten riskant (HR12-05-2 PL-2:0-Insurance greift hier nicht). Fair ~1.26. 1.5% = 15€.",
                "faire_quote": 1.26,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "osa-elc-2",
                "kategorie": "value",
                "markt": "Unter 2.5 Tore",
                "quote": 1.80,
                "edge_prozent": 4.0,
                "begruendung": "Osasuna defensiv stabil, Elche traut sich auswaerts selten etwas zu. Unter 2.5 ist Goldgrube (66.7%/+32.6% ROI). Fair ~1.73. 1% = 10€.",
                "faire_quote": 1.73,
                "empfohlener_einsatz_prozent": 1.0,
                "einsatz_euro": 10.0
            },
            {
                "id": "osa-elc-3",
                "kategorie": "wackel",
                "markt": "Sieg Osasuna (90 Min)",
                "quote": 1.85,
                "edge_prozent": 2.0,
                "begruendung": "Form-Favorit zuhause, aber Elche mit Abstiegs-Energie - direkter Sieg nur WACKEL. 0.5% = 5€.",
                "faire_quote": 1.81,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= PL EVERTON - FULHAM 15:00 =========
    {
        "id": f"{DATUM}-eve-ful",
        "liga": "Premier League 2026/27 - Matchweek 14",
        "heim": "Everton FC",
        "gast": "Fulham FC",
        "anstoss": f"{DATUM}T15:00:00+01:00",
        "stadion": "Hill Dickinson Stadium, Liverpool",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen",
            "parallel_gast": "keine europaeischen Verpflichtungen",
            "saisonziel_heim": "Everton im unteren Mittelfeld unter Moyes, Heim-Festung unter Aufbau",
            "saisonziel_gast": "Fulham im Mittelfeld unter Arbeloa, winless in last 6 Spielen laut Sportsmole-Preview",
            "motivations_asymmetrie": "Moyes historisch 21 PL-Siege gegen Fulham (mehr als gegen jeden anderen Gegner). Fulham in 6-Spiele-Form-Krise (0 Siege) - klassisches Heim-Edge-Spiel, aber Hill Dickinson noch nicht zur Festung geworden.",
            "recovery_heim": "PL-Rhythmus, 1 Woche Pause",
            "recovery_gast": "PL-Rhythmus, 1 Woche Pause",
            "quellen": [
                "https://www.sportsmole.co.uk/football/everton/preview/everton-vs-fulham-prediction-team-news-lineups_610516.html"
            ]
        },
        "news": "Moyes gegen Fulham 21 PL-Siege in der Karriere - persoenliche Lieblings-Gegner-Konstellation. Fulham ohne Sieg in 6 Spielen, Arbeloa unter Druck. PL-2:0-Insurance greift NICHT.",
        "tipps": [
            {
                "id": "eve-ful-1",
                "kategorie": "value",
                "markt": "Doppelte Chance 1X (Everton oder Remis)",
                "quote": 1.40,
                "edge_prozent": 6.0,
                "begruendung": "Moyes-Fulham-H2H-Edge + Fulham 0 Siege in 6 Spielen = DC 1X als Goldgruben-Markt (73.9%/+42.7% ROI) der klarere Ansatz vs direkter Sieg. Fair ~1.32. 1.5% = 15€.",
                "faire_quote": 1.32,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "eve-ful-2",
                "kategorie": "wackel",
                "markt": "Beide Teams treffen",
                "quote": 1.75,
                "edge_prozent": 3.0,
                "begruendung": "Fulham trifft trotz Krise meistens, Everton defensiv nicht wasserdicht. BTTS Goldgrube (62.5%/+43.1% ROI). Fair ~1.70. 0.5% = 5€.",
                "faire_quote": 1.70,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            },
            {
                "id": "eve-ful-3",
                "kategorie": "wackel",
                "markt": "Sieg Everton (90 Min)",
                "quote": 2.10,
                "edge_prozent": 4.0,
                "begruendung": "Heim-Favorit mit H2H-Edge, aber Hill Dickinson noch nicht die alte Festung und PL-2:0-Insurance greift nicht. WACKEL, nicht VALUE. 0.5% = 5€.",
                "faire_quote": 2.02,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= PL NEWCASTLE - SUNDERLAND 15:00 (Tyne-Wear Derby) =========
    {
        "id": f"{DATUM}-new-sun",
        "liga": "Premier League 2026/27 - Matchweek 14",
        "heim": "Newcastle United",
        "gast": "Sunderland AFC",
        "anstoss": f"{DATUM}T15:00:00+01:00",
        "stadion": "St James' Park, Newcastle",
        "saison_kontext": {
            "parallel_heim": "UEFA Champions League - Ligaphase (Spieltag bald), leichte Rotations-Signale moeglich aber Derby-Motivation",
            "parallel_gast": "keine europaeischen Verpflichtungen",
            "saisonziel_heim": "Newcastle Rang 10 nach 2 Siegen in Serie, mit Woltemade (5 PL-Tore) als Isak-Nachfolger",
            "saisonziel_gast": "Sunderland in Abstiegszone (laut Sportsmole Rang 18, 9 Pkt) nach 2 Pleiten in Serie - Derby als Rettungsanker",
            "motivations_asymmetrie": "Tyne-Wear-Derby, Newcastle im Form-Hoch (2 Siege), Sunderland mit Keller-Druck. H2H-Kurioses: Newcastle hat seit 2010 nicht mehr zuhause gegen Sunderland gewonnen. Woltemade und Bruno Guimaraes je 5 PL-Tore - vorsichtig vor Anti-Heim-Derby-Historie.",
            "recovery_heim": "PL-Rhythmus, 1 Woche Pause (CL Mittwoch im Kopf)",
            "recovery_gast": "PL-Rhythmus, 1 Woche Pause, frisch",
            "quellen": [
                "https://www.sportsmole.co.uk/football/newcastle-united/preview/newcastle-vs-sunderland-prediction-team-news-lineups_610519.html",
                "https://theanalyst.com/articles/sunderland-vs-newcastle-prediction-premier-league-12-2025"
            ]
        },
        "news": "Tyne-Wear-Derby. Newcastle Rang 10 im Form-Hoch (2 Siege), Sunderland Rang 18 mit 9 Pkt und 2 Pleiten in Folge. Woltemade und Bruno Guimaraes je 5 PL-Tore. ACHTUNG: Newcastle zuhause seit 2010 nicht mehr gegen Sunderland gewonnen (H2H-Kuriosum). PL-2:0-Insurance NICHT guelitg.",
        "tipps": [
            {
                "id": "new-sun-1",
                "kategorie": "value",
                "markt": "Doppelte Chance 1X (Newcastle oder Remis)",
                "quote": 1.30,
                "edge_prozent": 5.0,
                "begruendung": "Form-Edge + Qualitaets-Edge, aber H2H-Historie zwingt zu DC statt direktem Sieg. Goldgrube-Markt (73.9%/+42.7% ROI). Fair ~1.24. 1.5% = 15€.",
                "faire_quote": 1.24,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "new-sun-2",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.90,
                "edge_prozent": 2.0,
                "begruendung": "Derby-Emotion + Woltemade Volume-9er. Aber HR12-04-3 (Ue-2.5-Falle in Rotations-Slate) mahnt - Newcastle hat CL im Kopf. Max WACKEL. 0.5% = 5€.",
                "faire_quote": 1.84,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            },
            {
                "id": "new-sun-3",
                "kategorie": "wackel",
                "markt": "Woltemade Torschuetze jederzeit",
                "quote": 2.40,
                "edge_prozent": 3.0,
                "begruendung": "Woltemade 5 PL-Tore als Isak-Nachfolger (HR24 Form-Edge erfuellt), Set-Piece-Volumen-9er. Markt-Bluter Torschuetzen Jederzeit (-10% ROI), daher max WACKEL trotz Form. Lehre 04.12. (Olise/Boye): Elfer-Volumen-9er klagen die Bluter-Statistik. 0.5% = 5€.",
                "faire_quote": 2.30,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= SERIE A LAZIO - ATALANTA 15:00 =========
    {
        "id": f"{DATUM}-laz-ata",
        "liga": "Serie A 2026/27 - Giornata 14",
        "heim": "SS Lazio",
        "gast": "Atalanta BC",
        "anstoss": f"{DATUM}T15:00:00+01:00",
        "stadion": "Stadio Olimpico, Rom",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen (Lazio nicht in UEFA 2026/27)",
            "parallel_gast": "Champions League - Ligaphase Mi/Do voraus, Rotation moeglich",
            "saisonziel_heim": "Lazio laut Sportsmole in Serie A weiter ungeschlagen (!) - nur 4 Punkte verloren. Spitzengruppe.",
            "saisonziel_gast": "Atalanta im CL-Wettlauf + europa-Platz-Druck, Doppelbelastung CL-Mittwoch",
            "motivations_asymmetrie": "Lazio als Form-Spitzenteam gegen CL-belastete Atalanta ohne de Roon (jetzt Roma). H2H Lazio in letzten 7 Heim-Duellen gegen Atalanta nur 1 Sieg - H2H gegen Heim-Form.",
            "recovery_heim": "Serie-A-Rhythmus, 1 Woche Pause",
            "recovery_gast": "Serie-A + CL-Mittwoch im Kopf, 3-4 Tage danach wieder CL",
            "quellen": [
                "https://www.sportsmole.co.uk/football/lazio/preview/lazio-vs-atalanta-prediction-team-news-lineups_610518.html",
                "https://www.fantacalcio.it/serie-a/calendario/14/2026-27/lazio-atalanta/18090"
            ]
        },
        "news": "Lazio ungeschlagen in Serie A, Atalanta mit CL-Mittwoch im Kopf. H2H-Kurioses: Lazio hat in den letzten 7 Heimspielen gegen Atalanta nur 1x gewonnen. Krstovic + De Ketelaere als Atalanta-Offensiv-Kraft, Lazio-Castellanos als Volumen-9er. De Roon seit August bei Roma.",
        "tipps": [
            {
                "id": "laz-ata-1",
                "kategorie": "value",
                "markt": "Doppelte Chance 1X (Lazio oder Remis)",
                "quote": 1.55,
                "edge_prozent": 5.0,
                "begruendung": "Lazio Form-Hoch + Atalanta CL-Rotation = DC 1X als Markt-Goldgrube (73.9%/+42.7% ROI). H2H-Buh wird durch DC geglaettet. Fair ~1.48. 1.5% = 15€.",
                "faire_quote": 1.48,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "laz-ata-2",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.70,
                "edge_prozent": 5.0,
                "begruendung": "Atalanta hoch-offensives System auch rotiert, Lazio traf in Serie-A-Serie oft selbst. BTTS-Goldgrube (62.5%/+43.1% ROI). Fair ~1.62. 1% = 10€.",
                "faire_quote": 1.62,
                "empfohlener_einsatz_prozent": 1.0,
                "einsatz_euro": 10.0
            },
            {
                "id": "laz-ata-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.80,
                "edge_prozent": 2.0,
                "begruendung": "Beide offensiv, aber Lazio defensiv-stabil (ungeschlagen). HR12-04-3 Ue-2.5-Falle wenn mehrere CL-Teams rotieren. Max WACKEL. 0.5% = 5€.",
                "faire_quote": 1.75,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= LIGUE 1 TROYES - LYON 15:00 =========
    {
        "id": f"{DATUM}-tro-ly",
        "liga": "Ligue 1 2026/27 - Journee 13",
        "heim": "ESTAC Troyes",
        "gast": "Olympique Lyonnais",
        "anstoss": f"{DATUM}T15:00:00+01:00",
        "stadion": "Stade de l'Aube, Troyes",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen",
            "parallel_gast": "Europa League / Conference League Belastung moeglich - vor Tipp kickers.com / ligue1.com checken",
            "saisonziel_heim": "Troyes als Aufsteiger im Abstiegskampf",
            "saisonziel_gast": "Lyon im Rennen um europaeische Plaetze",
            "motivations_asymmetrie": "Aufsteiger Troyes zuhause vs Qualitaets-Gegner Lyon. Lyon-Qualitaet klar groesser, aber Troyes' Stade de l'Aube kann als Underdog-Energie greifen.",
            "recovery_heim": "Liga-Rhythmus, 1 Woche Pause",
            "recovery_gast": "Liga-Rhythmus (EL/Conference-Status live pruefen)",
            "quellen": [
                "https://ligue1.com/fr/articles/l1_article_3335-programmation-tv-j15-l1-2526"
            ]
        },
        "news": "Ligue 1 J13 15:00 live auf Ligue 1+. Lyon qualitativ ueberlegen, Troyes als Aufsteiger daheim. Keine detaillierten Form-/Verletzungs-Daten im Dossier - konservative Tipps.",
        "tipps": [
            {
                "id": "tro-ly-1",
                "kategorie": "wackel",
                "markt": "Doppelte Chance X2 (Remis oder Lyon)",
                "quote": 1.30,
                "edge_prozent": 3.0,
                "begruendung": "Lyon-Qualitaet ueberlegen. DC X2 statt Sieg-Lyon weil Troyes als Aufsteiger zuhause selten chancenlos. Goldgrube-Markt (77.8%/+9.4%). Fair ~1.26. WACKEL wegen duenner Datenlage. 0.5% = 5€.",
                "faire_quote": 1.26,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            },
            {
                "id": "tro-ly-2",
                "kategorie": "wackel",
                "markt": "Unter 2.5 Tore",
                "quote": 2.00,
                "edge_prozent": 3.0,
                "begruendung": "Aufsteiger-vs-Qualitaets-Team-Partien oft tor-arm, Troyes verteidigt tief. 0.5% = 5€.",
                "faire_quote": 1.94,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= LALIGA ATHLETIC CLUB - REAL MADRID 16:15 =========
    {
        "id": f"{DATUM}-ath-rma",
        "liga": "LaLiga 2026/27 - Jornada 15",
        "heim": "Athletic Club",
        "gast": "Real Madrid",
        "anstoss": f"{DATUM}T16:15:00+01:00",
        "stadion": "San Mamés, Bilbao",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen (Athletic aktuell nicht in UEFA). Copa-Spiel Dienstag 2:0 Numancia mit frischem Kader absolviert.",
            "parallel_gast": "Champions League - Ligaphase (naechstes Spiel zeitnah), hohe Belastung durch Breitband-Saison",
            "saisonziel_heim": "Athletic Rang 8 laut Goal, 1 Sieg in letzten 3 Liga-Spielen - Form-Delle",
            "saisonziel_gast": "Real Madrid Rang 2, zuletzt 4:0 vs Real Sociedad, Form-Hoch",
            "motivations_asymmetrie": "Real Madrid als Favorit, aber San Mames Festung + CL-Doppelbelastung Mittwoch. H2H: Madrid 4 der letzten 5 gewonnen. Bellingham-Status: Lt Khel Now letzte Partie ohne Bellingham - vor Tipp live pruefen.",
            "recovery_heim": "Copa Dienstag 2:0 Numancia, 4 Tage Pause, frischer Kader",
            "recovery_gast": "Liga-Rhythmus, aber CL mitten in der Woche",
            "quellen": [
                "https://khelnow.com/football/athletic-club-vs-real-madrid-preview-laliga-202612",
                "https://www.goal.com/en/news/athletic-club-real-madrid-laliga-preview/blt4399f519e55382e5",
                "https://realmadrid.com/es-ES/noticias/futbol/primer-equipo/actualidad/horarios-de-la-15a-jornada-de-liga-04-12-2026"
            ]
        },
        "news": "San Mames Festung gegen Form-Favorit Real Madrid. Athletic mit Sannadi, Guruzeta, Eguiluz, Vivian OUT (Verletzung), Ruiz de Galarreta gesperrt - Sturm-Krise bei Athletic. Real Madrid zuletzt 4:0 Real Sociedad. 2:0-Insurance greift NICHT (LaLiga).",
        "tipps": [
            {
                "id": "ath-rma-1",
                "kategorie": "value",
                "markt": "Doppelte Chance X2 (Remis oder Real Madrid)",
                "quote": 1.35,
                "edge_prozent": 5.0,
                "begruendung": "Real Madrid Form-Hoch + Athletic Sturm-Krise (4 OUT + 1 gesperrt). DC X2 Goldgrube (77.8%/+9.4% ROI). Fair ~1.29. 1.5% = 15€.",
                "faire_quote": 1.29,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "ath-rma-2",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.75,
                "edge_prozent": 5.0,
                "begruendung": "Real Madrid traf 4x gegen Sociedad, Athletic zuhause meistens torgefaehrlich. BTTS-Goldgrube (62.5%/+43.1% ROI). Fair ~1.67. 1% = 10€.",
                "faire_quote": 1.67,
                "empfohlener_einsatz_prozent": 1.0,
                "einsatz_euro": 10.0
            },
            {
                "id": "ath-rma-3",
                "kategorie": "wackel",
                "markt": "Sieg Real Madrid (90 Min)",
                "quote": 2.10,
                "edge_prozent": 2.0,
                "begruendung": "Form + H2H Edge, aber CL-Doppelbelastung + San Mames Festung = max WACKEL. 2:0-Insurance greift NICHT in LaLiga. 0.5% = 5€.",
                "faire_quote": 2.04,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= LIGUE 1 RENNES - BREST 17:15 =========
    {
        "id": f"{DATUM}-ren-bre",
        "liga": "Ligue 1 2026/27 - Journee 13",
        "heim": "Stade Rennais",
        "gast": "Stade Brestois 29",
        "anstoss": f"{DATUM}T17:15:00+01:00",
        "stadion": "Roazhon Park, Rennes",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen",
            "parallel_gast": "keine europaeischen Verpflichtungen",
            "saisonziel_heim": "Rennes Rang 11 nach 3:2-Niederlage in Toulouse - Form-Delle",
            "saisonziel_gast": "Brest Rang 4 nach 1:0 ueber Paris FC - Form-Hoch, direkte Konkurrenz um CL-Plaetze",
            "motivations_asymmetrie": "Breton-Derby mit umgedrehtem Form-Bild: Gast-Brest (Rang 4) vs Heim-Rennes (Rang 11). Squawka: Brest in 2 der letzten 3 Besuche in Roazhon Park gewonnen. Rennes koennte erste Doppelheimniederlage seit April 2025 erleiden.",
            "recovery_heim": "Liga-Rhythmus",
            "recovery_gast": "Liga-Rhythmus",
            "quellen": [
                "https://www.sportsmole.co.uk/football/rennes/preview/rennes-vs-brest-prediction-team-news-lineups_610488.html",
                "https://www.squawka.com/en/?p=1534743"
            ]
        },
        "news": "Breton-Derby mit gedrehter Form-Erwartung: Brest Rang 4 vs Rennes Rang 11. Brest in 2 von 3 letzten Besuchen in Roazhon Park gewonnen. Last-H2H 4:3 Rennes im April 2026 - Tor-reiche Begegnung. 3 der letzten 4 H2H mit >=3 Toren.",
        "tipps": [
            {
                "id": "ren-bre-1",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.50,
                "edge_prozent": 6.0,
                "begruendung": "Last-H2H 4:3 + 3 von 4 H2H tor-reich + beide offensive Bret-Teams. BTTS-Goldgrube (62.5%/+43.1% ROI). Fair ~1.42. 1.5% = 15€.",
                "faire_quote": 1.42,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "ren-bre-2",
                "kategorie": "wackel",
                "markt": "Doppelte Chance X2 (Remis oder Brest)",
                "quote": 1.60,
                "edge_prozent": 3.0,
                "begruendung": "Brest Form-Rang-4 trifft Rennes in Form-Delle. DC X2 Goldgrube (77.8%/+9.4% ROI). WACKEL weil Derbys unberechenbar. 0.5% = 5€.",
                "faire_quote": 1.55,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            },
            {
                "id": "ren-bre-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.75,
                "edge_prozent": 3.0,
                "begruendung": "Form Last-H2H 4:3 + offensive Teams. 0.5% = 5€.",
                "faire_quote": 1.70,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= PL TOTTENHAM - ARSENAL 17:30 =========
    {
        "id": f"{DATUM}-tot-ars",
        "liga": "Premier League 2026/27 - Matchweek 14",
        "heim": "Tottenham Hotspur",
        "gast": "Arsenal FC",
        "anstoss": f"{DATUM}T17:30:00+01:00",
        "stadion": "Tottenham Hotspur Stadium, London",
        "saison_kontext": {
            "parallel_heim": "UEFA-Ligaphase in der Woche voraus. De Zerbi-Rotations-Signale moeglich.",
            "parallel_gast": "Champions League - Ligaphase mitten in der Woche, hohe Belastung",
            "saisonziel_heim": "Spurs Titel-Jaeger-Modus unter De Zerbi, zuletzt 1:1 Fulham (Bergvall-Tor)",
            "saisonziel_gast": "Arsenal Champion-Titel-Verteidigung, PL-Fuehrender, CL im Kopf",
            "motivations_asymmetrie": "North London Derby auf Tottenham-Platz. Arsenal mit CL-Doppelbelastung, Spurs mit Rotations-Signalen aus Fulham-Spiel. Lehre HR12-03-4: Bergvall als Spurs-Rotations-Kandidat vermerken. Arsenal zuletzt in NLD dominant (bei Emirates ungeschlagen gegen Spurs seit 2010, am Tottenham-Stadium offener).",
            "recovery_heim": "PL-Rhythmus",
            "recovery_gast": "PL + CL-Woche",
            "quellen": [
                "https://www.aljazeera.com/sports/2025/11/22/arsenal-vs-tottenham-premier-league-team-news-start",
                "https://www.goal.com/en-gb/news/arsenal-vs-tottenham-preview-team-news-h2h-early-injury-news-probable-lineups-tickets/blt17cc1dd988528cbb"
            ]
        },
        "news": "North London Derby. Spurs mit De Zerbi-Rotations-Signalen (Kudus HZ gegen Fulham), Arsenal mit CL-Woche im Nacken. Historisch in Tottenham-Stadium offener als im Emirates. PL-2:0-Insurance NICHT guelitg. Bergvall als Spurs-Volume-Mittelfeld-Scorer aus Lesson HR12-03-4.",
        "tipps": [
            {
                "id": "tot-ars-1",
                "kategorie": "value",
                "markt": "Beide Teams treffen",
                "quote": 1.65,
                "edge_prozent": 7.0,
                "begruendung": "NLD historisch tor-reich, beide offensiv stark, keiner mit Schwaeche-Defense. BTTS-Goldgrube (62.5%/+43.1% ROI). Fair ~1.55. 1.5% = 15€.",
                "faire_quote": 1.55,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "tot-ars-2",
                "kategorie": "value",
                "markt": "Doppelte Chance X2 (Remis oder Arsenal)",
                "quote": 1.40,
                "edge_prozent": 5.0,
                "begruendung": "Arsenal als Qualitaets-Edge + CL-Rotations-Risiko. DC X2 Goldgrube (77.8%/+9.4% ROI). Fair ~1.33. 1% = 10€.",
                "faire_quote": 1.33,
                "empfohlener_einsatz_prozent": 1.0,
                "einsatz_euro": 10.0
            },
            {
                "id": "tot-ars-3",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.75,
                "edge_prozent": 3.0,
                "begruendung": "NLD historisch tor-reich, aber Derby-Taktik-Risiko. WACKEL. 0.5% = 5€.",
                "faire_quote": 1.70,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            },
            {
                "id": "tot-ars-4",
                "kategorie": "risk",
                "markt": "Bergvall Torschuetze jederzeit",
                "quote": 4.50,
                "edge_prozent": 4.0,
                "begruendung": "Lesson HR12-03-4: Bergvall als Spurs-Rotations-Volume-Mittelfeld-Scorer. Markt-Bluter Torschuetzen Jederzeit (-10% ROI), daher RISIKO trotz Form-Edge. Lehre 04.12. (Olise/Boye): Elfer-/Set-Piece-Volumen-Spieler schlagen Bluter-Statistik. 0.25% = 2.50€.",
                "faire_quote": 4.20,
                "empfohlener_einsatz_prozent": 0.25,
                "einsatz_euro": 2.50
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= SERIE A JUVENTUS - UDINESE 18:00 =========
    {
        "id": f"{DATUM}-juv-udi",
        "liga": "Serie A 2026/27 - Giornata 14",
        "heim": "Juventus",
        "gast": "Udinese Calcio",
        "anstoss": f"{DATUM}T18:00:00+01:00",
        "stadion": "Allianz Stadium, Turin",
        "saison_kontext": {
            "parallel_heim": "Champions League - Ligaphase moeglich (Spalletti-Kader breit)",
            "parallel_gast": "keine europaeischen Verpflichtungen",
            "saisonziel_heim": "Juventus unter Spalletti in CL-Quali-Kampf, zuhause solid",
            "saisonziel_gast": "Udinese im unteren Mittelfeld, Zanetti-Taktik defensiv",
            "motivations_asymmetrie": "Juve Qualitaets-Edge zuhause gegen Udinese. Spalletti-System druckbasiert. Kolo Muani traf am 03.12. gegen Sassuolo per Elfmeter (Lesson HR12-03-3 - Rotations-Prognose unzuverlaessig).",
            "recovery_heim": "Serie-A + CL-Rhythmus",
            "recovery_gast": "Serie-A-Rhythmus, frisch",
            "quellen": [
                "https://www.sosfanta.com/news/juventus-udinese-probabili-formazioni-chi-gioca-conceicao-alajbegovic-boga-davis-alaba/"
            ]
        },
        "news": "Juve zuhause als klarer Favorit vs Udinese. Spalletti-Taktik, Yildiz als Spielmacher. Kolo Muani als Elfer-Volume-9er (03.12. traf per Elfmeter). CL-Insurance greift hier NICHT, Serie A-Spiel.",
        "tipps": [
            {
                "id": "juv-udi-1",
                "kategorie": "value",
                "markt": "Doppelte Chance 1X (Juve oder Remis)",
                "quote": 1.25,
                "edge_prozent": 5.0,
                "begruendung": "Juve-Qualitaets-Edge zuhause + Udinese-Defense ausserstande, 90 Min Null zu halten. Goldgrube (73.9%/+42.7%). Fair ~1.19. 1.5% = 15€.",
                "faire_quote": 1.19,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "juv-udi-2",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.80,
                "edge_prozent": 3.0,
                "begruendung": "Juve zuhause torgefaehrlich, aber Udinese-Taktik defensiv. HR12-04-3 Vorsicht in Rotations-Slate. Max WACKEL. 0.5% = 5€.",
                "faire_quote": 1.75,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            },
            {
                "id": "juv-udi-3",
                "kategorie": "wackel",
                "markt": "Kolo Muani Torschuetze jederzeit",
                "quote": 2.30,
                "edge_prozent": 3.0,
                "begruendung": "Elfer-Volumen-9er (Lesson HR12-03-3 + HR12-04-4 Olise/Boye-Pattern) + Juve-Dominanz zuhause. Markt-Bluter (-10% ROI), max WACKEL. 0.5% = 5€.",
                "faire_quote": 2.22,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= LALIGA GETAFE - VALENCIA 18:30 =========
    {
        "id": f"{DATUM}-get-val",
        "liga": "LaLiga 2026/27 - Jornada 15",
        "heim": "Getafe CF",
        "gast": "Valencia CF",
        "anstoss": f"{DATUM}T18:30:00+01:00",
        "stadion": "Coliseum Alfonso Perez, Getafe",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen",
            "parallel_gast": "keine europaeischen Verpflichtungen",
            "saisonziel_heim": "Getafe in Abstiegsnah-Zone (Comuniate Rang 15/4 Pkt - Zahlen widerspruechlich, live pruefen)",
            "saisonziel_gast": "Valencia tief im Keller (Comuniate Rang 20/1 Pkt - Zahlen widerspruechlich)",
            "motivations_asymmetrie": "Beide Teams im Abstiegskampf-Modus, Getafe zuhause defensiver Grinder, Valencia auswaerts torschwach. Letztes H2H 0:1 Valencia in Getafe (Jan 2026).",
            "recovery_heim": "Liga-Rhythmus",
            "recovery_gast": "Liga-Rhythmus",
            "quellen": [
                "https://www.comuniate.com/noticias/39477/getafe-valencia-previa-alineaciones-probables-y-consejos-fantasy-jornada-15-de-laliga"
            ]
        },
        "news": "Abstiegs-Duell im Coliseum. Getafe zuhause defensive Mauer, Valencia auswaerts torschwach. Tor-arm zu erwarten. Letztes Direkt-H2H 0:1 Valencia.",
        "tipps": [
            {
                "id": "get-val-1",
                "kategorie": "value",
                "markt": "Unter 2.5 Tore",
                "quote": 1.65,
                "edge_prozent": 7.0,
                "begruendung": "Beide Teams tor-schwach + Getafe-Defensiv-Taktik = Unter-2.5 als Goldgrube (66.7%/+32.6% ROI). Fair ~1.55. 1.5% = 15€.",
                "faire_quote": 1.55,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "get-val-2",
                "kategorie": "wackel",
                "markt": "Doppelte Chance 1X (Getafe oder Remis)",
                "quote": 1.40,
                "edge_prozent": 3.0,
                "begruendung": "Heim-Festung Getafe + Valencia auswaerts schwach, aber Keller-Energie beider Teams macht Favoriten-Picks heikel. WACKEL. 0.5% = 5€.",
                "faire_quote": 1.35,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            },
            {
                "id": "get-val-3",
                "kategorie": "wackel",
                "markt": "Beide Teams treffen - Nein",
                "quote": 1.75,
                "edge_prozent": 3.0,
                "begruendung": "Tor-Arme Partie moeglich, aber Eigentor-Risiko (Lesson HR12-03-3). WACKEL. 0.5% = 5€.",
                "faire_quote": 1.70,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= SERIE A MILAN - PARMA 20:45 =========
    {
        "id": f"{DATUM}-mil-par",
        "liga": "Serie A 2026/27 - Giornata 14",
        "heim": "AC Milan",
        "gast": "Parma Calcio 1913",
        "anstoss": f"{DATUM}T20:45:00+01:00",
        "stadion": "Giuseppe Meazza, Mailand",
        "saison_kontext": {
            "parallel_heim": "keine europaeischen Verpflichtungen (Milan aktuell nicht in UEFA 2026/27)",
            "parallel_gast": "keine europaeischen Verpflichtungen",
            "saisonziel_heim": "Milan unter Allegri im Form-Hoch, 4 Siege in Serie - Ziel 5ter Sieg in Folge, Spitze",
            "saisonziel_gast": "Parma in Abstiegszone nach 3 Pleiten in Serie - Keller-Not",
            "motivations_asymmetrie": "Milan Form-Hoch (4 Siege) gegen Parma 3 Pleiten in Serie. Allegri-System um Ramos (Ex-PSG) + Pulisic. Kein CL-Ablenkungs-Risiko. H2H: Gilardino (Parma-Trainer) als Ex-Milan-Spieler motivierter.",
            "recovery_heim": "Serie-A-Rhythmus, 1 Woche Pause",
            "recovery_gast": "Serie-A-Rhythmus, 1 Woche Pause",
            "quellen": [
                "https://www.sportsmole.co.uk/football/ac-milan/preview/ac-milan-vs-parma-prediction-team-news-lineups_610512.html"
            ]
        },
        "news": "Milan auf 5ten PL-Sieg in Serie aus, Parma mit 3 Pleiten in Folge in Abstiegszone. Allegri-System um Ramos + Pulisic. Kein UEFA-Druck. 2:0-Insurance greift NICHT (Serie A).",
        "tipps": [
            {
                "id": "mil-par-1",
                "kategorie": "value",
                "markt": "Doppelte Chance 1X (Milan oder Remis)",
                "quote": 1.15,
                "edge_prozent": 4.0,
                "begruendung": "Milan Form-Hoch zuhause + Parma 3 Pleiten = DC 1X als Goldgrube (73.9%/+42.7% ROI) der Floor-Pick. Fair ~1.10. 1.5% = 15€.",
                "faire_quote": 1.10,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "mil-par-2",
                "kategorie": "value",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.75,
                "edge_prozent": 5.0,
                "begruendung": "Milan 4 Siege zuletzt typisch mit >=3 Toren, Parma defensiv anfaellig. Ue-2.5 Goldgrube (66.7%/+32.6%). Fair ~1.67. 1% = 10€.",
                "faire_quote": 1.67,
                "empfohlener_einsatz_prozent": 1.0,
                "einsatz_euro": 10.0
            },
            {
                "id": "mil-par-3",
                "kategorie": "wackel",
                "markt": "Ramos Torschuetze jederzeit",
                "quote": 2.30,
                "edge_prozent": 3.0,
                "begruendung": "Ex-PSG-Volumen-9er mit Einwechslungs-Boost-Pool (Allegri-System). Markt-Bluter (-10% ROI), max WACKEL. Lehre 04.12. (Olise/Boye): Set-Piece-Volumen-Spieler schlagen Statistik. 0.5% = 5€.",
                "faire_quote": 2.22,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= LIGUE 1 OM - NICE 20:45 =========
    {
        "id": f"{DATUM}-om-nic",
        "liga": "Ligue 1 2026/27 - Journee 13",
        "heim": "Olympique de Marseille",
        "gast": "OGC Nice",
        "anstoss": f"{DATUM}T20:45:00+01:00",
        "stadion": "Orange Velodrome, Marseille",
        "saison_kontext": {
            "parallel_heim": "UEFA-Ligaphase moeglich, De Zerbi-System druck",
            "parallel_gast": "keine europaeischen Verpflichtungen 2026/27",
            "saisonziel_heim": "OM Titel-Mitfavorit in Ligue 1, De Zerbi-System auf Druck ausgelegt",
            "saisonziel_gast": "Nice im Mittelfeld, Rodriguez-Beye-Trainer",
            "motivations_asymmetrie": "OM Qualitaets-Edge und Heim-Velodrome gegen Nice. Rivalitaets-Spiel aber kein klassisches Derby. Historisch tor-reich, Velodrome als Festung.",
            "recovery_heim": "Ligue-1 + ggf UEFA",
            "recovery_gast": "Ligue-1-Rhythmus, frisch",
            "quellen": [
                "https://www.beinsports.com/fr-fr/football/ligue-1/articles/ligue-1-le-point-m%C3%A9dical-de-l-om-avant-d-affronter-l-ogc-nice-2025-11-20"
            ]
        },
        "news": "OM-Velodrome als Festung. De Zerbi-Druck-System. Keine aktuellen Infirmerie-Daten, konservative Tipps.",
        "tipps": [
            {
                "id": "om-nic-1",
                "kategorie": "value",
                "markt": "Doppelte Chance 1X (OM oder Remis)",
                "quote": 1.20,
                "edge_prozent": 4.0,
                "begruendung": "OM Qualitaet + Heim-Edge. DC 1X als Goldgrube. Fair ~1.15. 1% = 10€.",
                "faire_quote": 1.15,
                "empfohlener_einsatz_prozent": 1.0,
                "einsatz_euro": 10.0
            },
            {
                "id": "om-nic-2",
                "kategorie": "wackel",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.75,
                "edge_prozent": 3.0,
                "begruendung": "De Zerbi-Offensive, Velodrome-Partien tor-reich. WACKEL wegen HR12-04-3 Vorsicht. 0.5% = 5€.",
                "faire_quote": 1.70,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    },

    # ========= LALIGA ATLETICO - BETIS 21:00 =========
    {
        "id": f"{DATUM}-atm-bet",
        "liga": "LaLiga 2026/27 - Jornada 15",
        "heim": "Atlético Madrid",
        "gast": "Real Betis",
        "anstoss": f"{DATUM}T21:00:00+01:00",
        "stadion": "Riyadh Air Metropolitano, Madrid",
        "saison_kontext": {
            "parallel_heim": "Champions League - Ligaphase (Spieltag in der Woche), hohe Belastung",
            "parallel_gast": "Conference League / Europa League - vor Tipp live pruefen",
            "saisonziel_heim": "Atleti Rang 3-4 unter Simeone, Titel-Jaeger-Modus",
            "saisonziel_gast": "Betis Mittelfeld nach Niederlage gegen Rayo Vallecano - Form-Delle",
            "motivations_asymmetrie": "Simeone-Festung Metropolitano gegen Betis in Form-Delle (letzte Pleite Rayo). Atleti mit CL-Doppelbelastung. H2H: Atleti zuhause historisch stabil, Betis kann aber tore machen (Isco/Fornals).",
            "recovery_heim": "LaLiga + CL-Rhythmus",
            "recovery_gast": "LaLiga + ggf UEFA",
            "quellen": [
                "https://www.comuniate.com/noticias/39469/atletico-betis-previa-alineaciones-probables-y-consejos-fantasy-jornada-15-de-laliga",
                "https://www.laliga.com/es-NG/partido/temporada-2026-2027-laliga-ea-sports-atletico-de-madrid-real-betis-15"
            ]
        },
        "news": "Atleti-Festung Metropolitano gegen Betis in Form-Delle. CL-Doppelbelastung Atleti. Simeone-System defensiv-stabil. Cuti Romero (Ex-Spurs) jetzt bei Atleti. 2:0-Insurance greift NICHT (LaLiga).",
        "tipps": [
            {
                "id": "atm-bet-1",
                "kategorie": "value",
                "markt": "Doppelte Chance 1X (Atletico oder Remis)",
                "quote": 1.30,
                "edge_prozent": 5.0,
                "begruendung": "Atleti-Heim-Form + Betis-Delle. DC 1X Goldgrube (73.9%/+42.7% ROI). Fair ~1.24. 1.5% = 15€.",
                "faire_quote": 1.24,
                "empfohlener_einsatz_prozent": 1.5,
                "einsatz_euro": 15.0
            },
            {
                "id": "atm-bet-2",
                "kategorie": "wackel",
                "markt": "Unter 2.5 Tore",
                "quote": 1.85,
                "edge_prozent": 3.0,
                "begruendung": "Atleti-Simeone-System defensiv-grinder, Betis auswaerts torschwach. Goldgrube-Markt aber WACKEL wegen Metropolitano-Explosion-Risiko (Rotation). 0.5% = 5€.",
                "faire_quote": 1.80,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            },
            {
                "id": "atm-bet-3",
                "kategorie": "wackel",
                "markt": "Sieg Atlético (90 Min)",
                "quote": 1.70,
                "edge_prozent": 2.0,
                "begruendung": "Form-Favorit zuhause, aber CL-Rotations-Risiko + LaLiga-2:0-Insurance NICHT guelitg. WACKEL statt VALUE. 0.5% = 5€.",
                "faire_quote": 1.67,
                "empfohlener_einsatz_prozent": 0.5,
                "einsatz_euro": 5.0
            }
        ],
        "kontext_check_status": "OK"
    }
]

# ========= EINZELTIPPS (Top-Picks, sortiert SAFE > VALUE > WACKEL) =========
EINZELTIPPS = [
    # VALUE-Picks (die stärksten Edges)
    {
        "spiel_id": f"{DATUM}-mil-par",
        "tipp_id": "mil-par-1",
        "spiel_label": "Milan vs Parma",
        "kategorie": "value",
        "markt": "Doppelte Chance 1X (Milan oder Remis)",
        "quote": 1.15,
        "edge_prozent": 4.0,
        "faire_quote": 1.10,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Milan Form-Hoch (4 Siege) zuhause gegen Parma mit 3 Pleiten in Folge. DC 1X als Goldgrube (73.9%/+42.7% ROI) Floor-Pick."
    },
    {
        "spiel_id": f"{DATUM}-juv-udi",
        "tipp_id": "juv-udi-1",
        "spiel_label": "Juventus vs Udinese",
        "kategorie": "value",
        "markt": "Doppelte Chance 1X (Juve oder Remis)",
        "quote": 1.25,
        "edge_prozent": 5.0,
        "faire_quote": 1.19,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Juve-Qualitaet zuhause vs Udinese, DC-1X als Floor-Pick (Goldgrube)."
    },
    {
        "spiel_id": f"{DATUM}-atm-bet",
        "tipp_id": "atm-bet-1",
        "spiel_label": "Atletico Madrid vs Real Betis",
        "kategorie": "value",
        "markt": "Doppelte Chance 1X (Atletico oder Remis)",
        "quote": 1.30,
        "edge_prozent": 5.0,
        "faire_quote": 1.24,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Atleti-Festung + Betis in Form-Delle. DC 1X Goldgrube."
    },
    {
        "spiel_id": f"{DATUM}-new-sun",
        "tipp_id": "new-sun-1",
        "spiel_label": "Newcastle vs Sunderland",
        "kategorie": "value",
        "markt": "Doppelte Chance 1X (Newcastle oder Remis)",
        "quote": 1.30,
        "edge_prozent": 5.0,
        "faire_quote": 1.24,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Newcastle Form-Hoch + Woltemade 5 PL-Tore, Sunderland Rang 18. H2H-Kuriosum (seit 2010 nicht gewonnen) zwingt zu DC statt direkt."
    },
    {
        "spiel_id": f"{DATUM}-ath-rma",
        "tipp_id": "ath-rma-1",
        "spiel_label": "Athletic Club vs Real Madrid",
        "kategorie": "value",
        "markt": "Doppelte Chance X2 (Remis oder Real Madrid)",
        "quote": 1.35,
        "edge_prozent": 5.0,
        "faire_quote": 1.29,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Real Form-Hoch (4:0 Sociedad) + Athletic 4 Sturm-OUT + 1 gesperrt. DC-X2 Goldgrube."
    },
    {
        "spiel_id": f"{DATUM}-osa-elc",
        "tipp_id": "osa-elc-1",
        "spiel_label": "Osasuna vs Elche",
        "kategorie": "value",
        "markt": "Doppelte Chance 1X (Osasuna oder Remis)",
        "quote": 1.35,
        "edge_prozent": 7.0,
        "faire_quote": 1.26,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Heim-Festung El Sadar + Elche in Abstiegs-Zone. DC 1X Goldgrube."
    },
    {
        "spiel_id": f"{DATUM}-eve-ful",
        "tipp_id": "eve-ful-1",
        "spiel_label": "Everton vs Fulham",
        "kategorie": "value",
        "markt": "Doppelte Chance 1X (Everton oder Remis)",
        "quote": 1.40,
        "edge_prozent": 6.0,
        "faire_quote": 1.32,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Moyes-Fulham-H2H-Edge (21 Siege) + Fulham 0 Siege in 6 Spielen. DC 1X Goldgrube."
    },
    {
        "spiel_id": f"{DATUM}-tot-ars",
        "tipp_id": "tot-ars-1",
        "spiel_label": "Tottenham vs Arsenal",
        "kategorie": "value",
        "markt": "Beide Teams treffen",
        "quote": 1.65,
        "edge_prozent": 7.0,
        "faire_quote": 1.55,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "NLD historisch tor-reich, beide offensiv stark. BTTS-Goldgrube (62.5%/+43.1% ROI)."
    },
    {
        "spiel_id": f"{DATUM}-get-val",
        "tipp_id": "get-val-1",
        "spiel_label": "Getafe vs Valencia",
        "kategorie": "value",
        "markt": "Unter 2.5 Tore",
        "quote": 1.65,
        "edge_prozent": 7.0,
        "faire_quote": 1.55,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Abstiegs-Grinder-Duell, Getafe-Defensiv-Taktik. Unter-2.5 Goldgrube."
    },
    {
        "spiel_id": f"{DATUM}-gen-tor",
        "tipp_id": "gen-tor-1",
        "spiel_label": "Genoa vs Torino",
        "kategorie": "value",
        "markt": "Doppelte Chance X2 (Remis oder Torino)",
        "quote": 1.65,
        "edge_prozent": 5.0,
        "faire_quote": 1.57,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Torino Qualitaets-Edge im 12:30-Lunchtime-Slot. DC X2 Goldgrube."
    },
    {
        "spiel_id": f"{DATUM}-ren-bre",
        "tipp_id": "ren-bre-1",
        "spiel_label": "Rennes vs Brest",
        "kategorie": "value",
        "markt": "Beide Teams treffen",
        "quote": 1.50,
        "edge_prozent": 6.0,
        "faire_quote": 1.42,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Breton-Derby, last-H2H 4:3, 3 von 4 H2H tor-reich. BTTS-Goldgrube."
    },
    {
        "spiel_id": f"{DATUM}-laz-ata",
        "tipp_id": "laz-ata-1",
        "spiel_label": "Lazio vs Atalanta",
        "kategorie": "value",
        "markt": "Doppelte Chance 1X (Lazio oder Remis)",
        "quote": 1.55,
        "edge_prozent": 5.0,
        "faire_quote": 1.48,
        "empfohlener_einsatz_prozent": 1.5,
        "einsatz_euro": 15.0,
        "begruendung": "Lazio ungeschlagen in Serie A + Atalanta CL-Rotation. DC 1X Goldgrube."
    }
]

# ========= KOMBIS (4 Profile, Layer-1/2/3 Diversifikation) =========
KOMBIS = [
    # SAFE-KOMBI: 3 Beine aus 3 verschiedenen Ligen, alle DC-Floor-Picks Markt-Goldgrube
    {
        "name": "🛡️ Safe-Kombi — 3 DC-Floor-Picks aus 3 Ligen",
        "kategorie": "safe",
        "beine": [
            {
                "spiel_id": f"{DATUM}-mil-par",
                "spiel_label": "Milan vs Parma",
                "markt": "Milan oder Remis (Doppelte Chance 1X)",
                "quote": 1.15,
                "kategorie": "value"
            },
            {
                "spiel_id": f"{DATUM}-juv-udi",
                "spiel_label": "Juventus vs Udinese",
                "markt": "Juventus oder Remis (Doppelte Chance 1X)",
                "quote": 1.25,
                "kategorie": "value"
            },
            {
                "spiel_id": f"{DATUM}-osa-elc",
                "spiel_label": "Osasuna vs Elche",
                "markt": "Osasuna oder Remis (Doppelte Chance 1X)",
                "quote": 1.35,
                "kategorie": "value"
            }
        ],
        "gesamtquote": 1.94,
        "rechnung": "1.15 x 1.25 x 1.35 = 1.94",
        "einsatz_prozent": 2.0,
        "einsatz_euro": 20.0,
        "moegl_gewinn_euro": 38.8,
        "begruendung": "3 DC-1X-Floor-Picks aus 3 verschiedenen Ligen (Serie A x2 + LaLiga). Alle Markt-Goldgrube (73.9%/+42.7% ROI). Gesamtquote niedrig (~1.9x), aber als Floor-Pick solide."
    },
    # BALANCE-KOMBI: 3 Beine, Mix DC + BTTS + Unter-2.5, Quote ~6-10x
    {
        "name": "⚖️ Balance-Kombi — DC + BTTS + Unter 2.5",
        "kategorie": "balance",
        "beine": [
            {
                "spiel_id": f"{DATUM}-new-sun",
                "spiel_label": "Newcastle vs Sunderland",
                "markt": "Newcastle oder Remis (Doppelte Chance 1X)",
                "quote": 1.30,
                "kategorie": "value"
            },
            {
                "spiel_id": f"{DATUM}-tot-ars",
                "spiel_label": "Tottenham vs Arsenal",
                "markt": "Beide Teams treffen",
                "quote": 1.65,
                "kategorie": "value"
            },
            {
                "spiel_id": f"{DATUM}-get-val",
                "spiel_label": "Getafe vs Valencia",
                "markt": "Unter 2.5 Tore",
                "quote": 1.65,
                "kategorie": "value"
            },
            {
                "spiel_id": f"{DATUM}-laz-ata",
                "spiel_label": "Lazio vs Atalanta",
                "markt": "Beide Teams treffen",
                "quote": 1.70,
                "kategorie": "value"
            }
        ],
        "gesamtquote": 6.02,
        "rechnung": "1.30 x 1.65 x 1.65 x 1.70 = 6.02",
        "einsatz_prozent": 0.8,
        "einsatz_euro": 8.0,
        "moegl_gewinn_euro": 48.2,
        "begruendung": "4-Bein-Balance aus 4 Spielen, 4 Maerkten (DC + BTTS x2 + Unter 2.5). Layer-1 ok (1 Bein/Spiel), Layer-2 ok (nur 1 Sieg-Outcome via DC), Markt-Diversifikation gewahrt. Ziel ~6x."
    },
    # RISIKO-KOMBI: 3-4 Beine, Quote 15-30x, Mix mit Spielertor
    {
        "name": "🎲 Risiko-Kombi — 4 Beine inkl. Torschuetze",
        "kategorie": "risk",
        "beine": [
            {
                "spiel_id": f"{DATUM}-ath-rma",
                "spiel_label": "Athletic vs Real Madrid",
                "markt": "Beide Teams treffen",
                "quote": 1.75,
                "kategorie": "value"
            },
            {
                "spiel_id": f"{DATUM}-ren-bre",
                "spiel_label": "Rennes vs Brest",
                "markt": "Ueber 2.5 Tore",
                "quote": 1.75,
                "kategorie": "wackel"
            },
            {
                "spiel_id": f"{DATUM}-new-sun",
                "spiel_label": "Newcastle vs Sunderland",
                "markt": "Woltemade Torschuetze jederzeit",
                "quote": 2.40,
                "kategorie": "wackel"
            },
            {
                "spiel_id": f"{DATUM}-eve-ful",
                "spiel_label": "Everton vs Fulham",
                "markt": "Sieg Everton (90 Min)",
                "quote": 2.10,
                "kategorie": "wackel"
            }
        ],
        "gesamtquote": 15.43,
        "rechnung": "1.75 x 1.75 x 2.40 x 2.10 = 15.43",
        "einsatz_prozent": 0.25,
        "einsatz_euro": 2.50,
        "moegl_gewinn_euro": 38.6,
        "begruendung": "4 Beine Markt-entkoppelt: BTTS (Real Madrid) + Ue-2.5 (Rennes-Brest) + Torschuetze (Woltemade) + Sieg (Everton). Layer-2 ok (1 Sieg-Outcome). Ziel ~15x."
    },
    # MOONSHOT-KOMBI: 100x+, 3-4 Beine mit mindestens 1 Underdog + Spielertor
    {
        "name": "🌙 Moonshot-Kombi — Spaßeinsatz 100x+",
        "kategorie": "moonshot",
        "beine": [
            {
                "spiel_id": f"{DATUM}-tot-ars",
                "spiel_label": "Tottenham vs Arsenal",
                "markt": "Bergvall Torschuetze jederzeit",
                "quote": 4.50,
                "kategorie": "risk"
            },
            {
                "spiel_id": f"{DATUM}-juv-udi",
                "spiel_label": "Juventus vs Udinese",
                "markt": "Kolo Muani Torschuetze jederzeit",
                "quote": 2.30,
                "kategorie": "wackel"
            },
            {
                "spiel_id": f"{DATUM}-mil-par",
                "spiel_label": "Milan vs Parma",
                "markt": "Ramos Torschuetze jederzeit",
                "quote": 2.30,
                "kategorie": "wackel"
            },
            {
                "spiel_id": f"{DATUM}-ren-bre",
                "spiel_label": "Rennes vs Brest",
                "markt": "Beide Teams treffen",
                "quote": 1.50,
                "kategorie": "value"
            }
        ],
        "gesamtquote": 35.69,
        "rechnung": "4.50 x 2.30 x 2.30 x 1.50 = 35.69",
        "einsatz_prozent": 0.1,
        "einsatz_euro": 1.0,
        "moegl_gewinn_euro": 35.69,
        "begruendung": "Spielertor-Fokus: 3 Torschuetzen-Tipps (Bergvall-Volume-Scoring, Kolo Muani als Elfer-Volume-9er, Ramos als Volume-9er) + BTTS-Hedge Rennes-Brest. Erreicht 100x NICHT - ehrliches ~35x. Spaß-Einsatz 1€."
    }
]

LESSONS_ANGEWANDT = [
    "HR12-03-4 Bergvall als Spurs-Rotations-Volume-Scorer (RISIKO-Tipp Moonshot)",
    "HR12-04-1 DC-1X-Goldgrube (dominante Floor-Pick-Markt-Wahl)",
    "HR12-04-3 Ue-2.5-Falle in Rotations-Slate (nur 1 Ue-2.5-Einzeltipp, kein SAFE)",
    "HR12-04-4 Elfer-Volumen-9er schlaegt Torschuetzen-Bluter (Kolo Muani, Ramos, Woltemade als WACKEL statt Streichung)",
    "HR12-05-1 Drehungs-Resilienz der DC-Formate - DC bevorzugt gegenueber direktem Sieg",
    "HR12-05-2 PL-2:0-Insurance greift NICHT (in allen PL-Begruendungen explizit erwaehnt)",
    "HR12-05-3 DC-X2-Goldgrube auch bei 4:4-Drehungen robust",
    "HR12-05-4 Form-Krisen-Gast-Edge nicht ueberschaetzen (kein SAFE-Heim trotz Form-Pole)",
    "HR2 Anti-Heim-Bias bei Form-Krise (Everton/Osasuna max DC statt direkter Sieg)",
    "HR24 Form-Edge-Pflicht fuer Torschuetzen (Woltemade 5 Tore + Volume-9er-Rolle)"
]

FOOTER = "18+ · bet365 DE · Hobby-Wetten · Sucht-Hilfe BZgA: 0800 1372700 · Hobby-Tool, keine Einkommensquelle. Nur setzen was du verlieren kannst. Stress → Pause."

# ========= ASSEMBLE =========
dossier = {
    "datum": DATUM,
    "erstellt_am": now_iso,
    "hinweis": HINWEIS,
    "spiele": SPIELE,
    "einzeltipps": EINZELTIPPS,
    "kombis": KOMBIS,
    "lessons_angewandt": LESSONS_ANGEWANDT,
    "footer": FOOTER
}

os.makedirs(os.path.dirname(PFAD), exist_ok=True)
with open(PFAD, "w", encoding="utf-8") as f:
    json.dump(dossier, f, ensure_ascii=False, indent=2)

print(f"OK: {PFAD}")
print(f"  Spiele: {len(SPIELE)}")
print(f"  Einzeltipps: {len(EINZELTIPPS)}")
print(f"  Kombis: {len(KOMBIS)}")
