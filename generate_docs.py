"""
Hilfsskript: Generiert die drei Beispiel-PDFs mit reportlab.
Ausführen: python generate_docs.py
"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_JUSTIFY


DOCS_DIR = Path(__file__).parent / "docs"
DOCS_DIR.mkdir(exist_ok=True)

styles = getSampleStyleSheet()
body = ParagraphStyle(
    "body_de",
    parent=styles["Normal"],
    fontSize=11,
    leading=16,
    alignment=TA_JUSTIFY,
    spaceAfter=8,
)
h1 = ParagraphStyle("h1_de", parent=styles["Heading1"], fontSize=16, spaceAfter=12)
h2 = ParagraphStyle("h2_de", parent=styles["Heading2"], fontSize=13, spaceAfter=8)


def build_pdf(filename: str, title: str, sections: list[tuple[str, list[str]]]) -> None:
    path = DOCS_DIR / filename
    doc = SimpleDocTemplate(
        str(path),
        pagesize=A4,
        rightMargin=2.5 * cm,
        leftMargin=2.5 * cm,
        topMargin=2.5 * cm,
        bottomMargin=2.5 * cm,
    )
    story = [Paragraph(title, h1), Spacer(1, 0.4 * cm)]
    for section_title, paragraphs in sections:
        story.append(Paragraph(section_title, h2))
        for para in paragraphs:
            story.append(Paragraph(para, body))
        story.append(Spacer(1, 0.3 * cm))
    doc.build(story)
    print(f"Erstellt: {path}")


# ─── Dokument 1: KI-Grundlagen ────────────────────────────────────────────────
build_pdf(
    "ki_grundlagen.pdf",
    "Künstliche Intelligenz – Grundlagen und Konzepte",
    [
        ("1. Was ist Künstliche Intelligenz?", [
            "Künstliche Intelligenz (KI) bezeichnet die Fähigkeit von Maschinen, Aufgaben auszuführen, "
            "die normalerweise menschliche Intelligenz erfordern. Dazu gehören Spracherkennung, "
            "Bildverarbeitung, Entscheidungsfindung und das Verstehen natürlicher Sprache.",
            "Der Begriff wurde 1956 von John McCarthy geprägt, der KI als 'die Wissenschaft und "
            "Technik der Herstellung intelligenter Maschinen' definierte. Seitdem hat sich das Feld "
            "enorm weiterentwickelt und umfasst heute Millionen von Forschern weltweit.",
            "KI lässt sich grob in schwache KI (Narrow AI) und starke KI (General AI) unterteilen. "
            "Schwache KI ist auf spezifische Aufgaben spezialisiert, wie Schach spielen oder Bilder "
            "klassifizieren. Starke KI – die menschenähnliches Denken über Domänen hinweg – existiert "
            "bislang noch nicht in der Praxis.",
        ]),
        ("2. Maschinelles Lernen", [
            "Maschinelles Lernen (ML) ist ein Teilgebiet der KI, bei dem Algorithmen aus Daten lernen, "
            "ohne explizit programmiert zu werden. Man unterscheidet drei Hauptparadigmen: überwachtes "
            "Lernen, unüberwachtes Lernen und bestärkendes Lernen.",
            "Beim überwachten Lernen werden Modelle auf gelabelten Datensätzen trainiert. Typische "
            "Anwendungen sind Klassifikation (z. B. Spam-Erkennung) und Regression (z. B. Preisprognosen). "
            "Bekannte Algorithmen sind Entscheidungsbäume, Support Vector Machines und lineare Regression.",
            "Unüberwachtes Lernen hingegen findet Muster in ungelabelten Daten. Clustering-Verfahren wie "
            "k-Means gruppieren ähnliche Datenpunkte. Dimensionsreduktionsverfahren wie PCA helfen, "
            "hochdimensionale Daten zu visualisieren.",
            "Bestärkendes Lernen basiert auf dem Prinzip von Belohnung und Strafe. Ein Agent interagiert "
            "mit einer Umgebung und lernt eine optimale Strategie (Policy). AlphaGo und ChatGPT sind "
            "prominente Beispiele für Systeme, die mit bestärkendem Lernen trainiert wurden.",
        ]),
        ("3. Neuronale Netze und Deep Learning", [
            "Neuronale Netze sind von der Struktur des menschlichen Gehirns inspirierte Modelle, "
            "bestehend aus Schichten künstlicher Neuronen. Tiefe neuronale Netze (Deep Learning) "
            "haben mehrere versteckte Schichten und können sehr komplexe Muster erlernen.",
            "Convolutional Neural Networks (CNNs) sind besonders effektiv für Bildverarbeitung. "
            "Recurrent Neural Networks (RNNs) und LSTMs eignen sich für sequenzielle Daten wie Text "
            "und Zeitreihen. Transformer-Architekturen revolutionieren seit 2017 die Sprachverarbeitung.",
            "Large Language Models (LLMs) wie GPT-4, LLaMA und Mistral sind auf riesigen Textmengen "
            "trainierte Transformer-Modelle. Sie können Text generieren, übersetzen, zusammenfassen "
            "und Fragen beantworten. Parameter-Zahlen reichen von Milliarden bis Billionen.",
        ]),
        ("4. Retrieval-Augmented Generation (RAG)", [
            "RAG kombiniert Large Language Models mit einer Wissensdatenbank. Anstatt alle Informationen "
            "im Modell zu speichern, werden relevante Dokumente zur Laufzeit abgerufen und dem LLM als "
            "Kontext übergeben. Dies reduziert Halluzinationen und ermöglicht aktuelle Informationen.",
            "Die RAG-Pipeline besteht aus drei Schritten: Indexierung (Dokumente werden in Vektoren "
            "umgewandelt und gespeichert), Retrieval (ähnliche Dokumente werden zur Anfrage gesucht) "
            "und Generation (der LLM generiert eine Antwort basierend auf Anfrage + Kontext).",
            "Vektordatenbanken wie ChromaDB, Pinecone oder Weaviate speichern die Embeddings. "
            "Embedding-Modelle wie OpenAI Ada, nomic-embed-text oder E5 wandeln Text in dichte "
            "Vektoren um, die semantische Ähnlichkeit messbaren machen.",
        ]),
        ("5. Anwendungsgebiete und Zukunft", [
            "KI findet heute Anwendung in Medizin (Diagnoseunterstützung, Wirkstoffforschung), "
            "Autonomem Fahren, Finanzwesen (Betrugserkennung, algorithmischer Handel), "
            "Naturwissenschaften (Proteinfaltung mit AlphaFold) und kreativem Schaffen.",
            "Ethische Fragen umfassen algorithmische Bias, Datenschutz, Transparenz und die "
            "Auswirkungen auf den Arbeitsmarkt. Regulierung wie der EU AI Act versucht, Risiken "
            "zu minimieren und Vertrauen in KI-Systeme zu fördern.",
        ]),
    ],
)

# ─── Dokument 2: Python Datenstrukturen ───────────────────────────────────────
build_pdf(
    "python_datenstrukturen.pdf",
    "Python Datenstrukturen – Ein praktischer Überblick",
    [
        ("1. Listen (list)", [
            "Listen sind geordnete, veränderliche Sequenzen in Python. Sie können Elemente "
            "beliebiger Typen enthalten und werden mit eckigen Klammern definiert: "
            "meine_liste = [1, 'zwei', 3.0, True].",
            "Wichtige Operationen: Zugriff per Index (liste[0]), Slicing (liste[1:3]), "
            "Anhängen (liste.append(x)), Einfügen (liste.insert(i, x)), Entfernen (liste.remove(x)) "
            "und Sortieren (liste.sort()). Listen-Komprehensionen erlauben elegante Transformationen: "
            "[x**2 for x in range(10) if x % 2 == 0].",
            "Listen haben O(1) Zugriff per Index, aber O(n) für Suche und Einfügen in der Mitte. "
            "Für häufiges Einfügen am Anfang eignen sich collections.deque besser.",
        ]),
        ("2. Tupel (tuple)", [
            "Tupel sind geordnete, unveränderliche Sequenzen. Einmal erstellt, können ihre Elemente "
            "nicht geändert werden. Syntax: mein_tupel = (1, 2, 3) oder mein_tupel = 1, 2, 3.",
            "Tupel eignen sich für unveränderliche Datensammlungen, Funktionsrückgaben mit mehreren "
            "Werten und als Dictionary-Keys (da sie hashbar sind). Named Tuples aus dem collections-Modul "
            "bieten benannten Zugriff: Point = namedtuple('Point', ['x', 'y']); p = Point(1, 2); p.x.",
            "Da Tupel unveränderlich sind, können Python-Interpreter sie intern optimieren. "
            "Tupel-Erstellung ist in der Regel schneller als Listen-Erstellung.",
        ]),
        ("3. Wörterbücher (dict)", [
            "Dictionaries sind Schlüssel-Wert-Paare mit O(1) Durchschnitts-Zugriffszeit dank "
            "Hashing. Seit Python 3.7 sind sie geordnet (Einfügereihenfolge). "
            "Syntax: person = {'name': 'Anna', 'alter': 30}.",
            "Wichtige Methoden: person.get('name', 'unbekannt') (sicherer Zugriff), "
            "person.keys(), person.values(), person.items() (zum Iterieren), "
            "person.update({'alter': 31}) und person.pop('name'). Dict-Komprehensionen: "
            "{k: v*2 for k, v in daten.items()}.",
            "defaultdict aus collections liefert automatisch Standardwerte für fehlende Schlüssel. "
            "Counter zählt Häufigkeiten. OrderedDict war vor Python 3.7 die Lösung für geordnete Dicts.",
        ]),
        ("4. Mengen (set)", [
            "Sets sind ungeordnete Sammlungen einzigartiger Elemente. Sie unterstützen "
            "mathematische Mengenoperationen: Vereinigung (|), Schnittmenge (&), "
            "Differenz (-) und symmetrische Differenz (^).",
            "Sets eignen sich für Duplikat-Entfernung: unique = set(meine_liste), "
            "für Mitgliedschaftsprüfung in O(1): 'element' in my_set, und für Mengenoperationen. "
            "frozenset ist die unveränderliche Variante, die als Dict-Key verwendet werden kann.",
            "Intern nutzen Sets Hashing, weshalb nur hashbare Objekte aufgenommen werden können. "
            "Listen und Dicts können daher nicht in Sets gespeichert werden.",
        ]),
        ("5. Stapel, Warteschlangen und weitere Strukturen", [
            "Python hat keine eingebauten Stack- oder Queue-Typen, aber Listen funktionieren als "
            "Stapel (LIFO) mit append() und pop(). Für Warteschlangen (FIFO) ist collections.deque "
            "mit appendleft() und pop() effizienter (O(1) beidseitig).",
            "heapq implementiert Min-Heaps auf Listen-Basis. heapq.heappush() und heapq.heappop() "
            "ermöglichen priorisierte Warteschlangen. Das kleinste Element liegt immer an Index 0.",
            "Für Thread-sichere Queues bietet das queue-Modul Queue, LifoQueue und PriorityQueue. "
            "Für sehr große Datenmengen sind numpy-Arrays oder pandas DataFrames die bessere Wahl.",
        ]),
    ],
)

# ─── Dokument 3: Klimawandel Fakten ───────────────────────────────────────────
build_pdf(
    "klimawandel_fakten.pdf",
    "Klimawandel – Fakten, Zahlen und Zusammenhänge",
    [
        ("1. Grundlagen des Klimawandels", [
            "Der Klimawandel bezeichnet die langfristige Verschiebung von Temperaturen und Wettermustern "
            "auf der Erde. Seit dem 20. Jahrhundert ist der menschliche Einfluss die Hauptursache – "
            "insbesondere durch die Verbrennung fossiler Brennstoffe wie Kohle, Öl und Gas.",
            "Der Treibhauseffekt ist ein natürlicher Prozess: Sonnenstrahlung erwärmt die Erdoberfläche, "
            "und Treibhausgase wie CO₂, Methan (CH₄) und Lachgas (N₂O) halten die Wärme in der "
            "Atmosphäre. Der menschgemachte Zusatz-Treibhauseffekt verstärkt diesen Prozess.",
            "CO₂-Konzentration in der Atmosphäre: Vorindustriell lag sie bei etwa 280 ppm (parts per "
            "million). Im Jahr 2023 überschritt sie erstmals 420 ppm – ein Anstieg von 50 Prozent. "
            "Dieser Wert ist höher als in den letzten 3 Millionen Jahren.",
        ]),
        ("2. Messbare Auswirkungen", [
            "Die globale Durchschnittstemperatur ist seit dem vorindustriellen Zeitalter um "
            "etwa 1,2 Grad Celsius gestiegen. Der letzte Dekade (2011–2020) war die wärmste "
            "seit Beginn der Aufzeichnungen. Das Jahr 2023 war das wärmste je gemessene Jahr.",
            "Der Meeresspiegel steigt durch thermische Ausdehnung des Wassers und das Schmelzen "
            "von Gletschern und Eisschilden. Seit 1900 ist der globale Meeresspiegel um etwa "
            "20 cm gestiegen. Die aktuelle Rate beträgt 3,7 mm pro Jahr.",
            "Arktisches Eis schmilzt dramatisch: Die Sommerausdehnung des arktischen Meereises "
            "ist seit 1979 um etwa 40 Prozent zurückgegangen. Die Permafrostschmelze setzt "
            "zusätzliches Methan frei – ein Treibhausgas, das 80-mal wirksamer als CO₂ ist.",
            "Extremwetterereignisse nehmen zu: Hitzewellen werden häufiger, länger und intensiver. "
            "Starkregen und Überflutungen nehmen in bestimmten Regionen zu, während andere Gebiete "
            "schlimmere Dürren erleben. Hurrikane werden zwar nicht häufiger, aber intensiver.",
        ]),
        ("3. Kippelemente und kritische Schwellen", [
            "Kippelemente sind Teile des Klimasystems, die bei Überschreitung eines Schwellwerts "
            "irreversibel kippen können: Grönländischer Eisschild, Westantarktischer Eisschild, "
            "Amazonas-Regenwald, Atlantische Umwälzzirkulation (AMOC) und andere.",
            "Wissenschaftler warnen, dass bei 1,5 bis 2 Grad Erwärmung mehrere Kippelemente "
            "gleichzeitig ausgelöst werden könnten – mit kaskadierenden Folgen. Das Überschreiten "
            "eines Kipppunkts könnte andere beschleunigen.",
        ]),
        ("4. Internationale Klimaziele und Maßnahmen", [
            "Das Pariser Abkommen von 2015 vereinbart, die Erderwärmung auf 1,5 bis 2 Grad Celsius "
            "über dem vorindustriellen Niveau zu begrenzen. 196 Länder haben es unterzeichnet. "
            "Aktuelle Politiken würden zu einer Erwärmung von 2,5 bis 3 Grad führen.",
            "Erneuerbare Energien wachsen rasant: Solar- und Windenergie sind heute oft günstiger "
            "als neue Kohle- oder Gaskraftwerke. 2023 machten Erneuerbare Energien etwa 30 Prozent "
            "der globalen Stromerzeugung aus. Der Ausbau muss sich bis 2030 verdreifachen.",
            "Carbon Capture and Storage (CCS) und Direct Air Capture (DAC) sind technische Lösungen, "
            "die CO₂ aus der Atmosphäre entfernen. Sie sind noch teuer (150–300 $ pro Tonne CO₂) "
            "und skalieren bislang nicht ausreichend.",
        ]),
        ("5. Deutschland und der Klimawandel", [
            "Deutschland hat sich verpflichtet, bis 2045 klimaneutral zu werden. Die Treibhausgase "
            "sollen bis 2030 um 65 Prozent gegenüber 1990 sinken. Im Jahr 2023 sanken die deutschen "
            "Emissionen auf 673 Millionen Tonnen CO₂-Äquivalent – das niedrigste Niveau seit 1950.",
            "Der Ausstieg aus der Kohleverstromung ist bis spätestens 2038 geplant, "
            "möglicherweise früher. Der Anteil erneuerbarer Energien am Bruttostromverbrauch "
            "betrug 2023 erstmals über 50 Prozent.",
        ]),
    ],
)

print("\nAlle PDFs erfolgreich erstellt!")
