<h1 align="center">Inoffizielle DHBW-LaTeX-Vorlage</h1>
<p align="center"><strong>Eine studentisch gepflegte, modulare Vorlage für wissenschaftliche Arbeiten an der DHBW</strong></p>
<p align="center">Praxisberichte · Projektarbeiten · Studienarbeiten · Bachelorarbeiten</p>
<p align="center"><a href="LICENSE"><img alt="Lizenz: Apache 2.0" src="https://img.shields.io/badge/License-Apache%202.0-blue.svg"></a></p>
<p align="center"><code>LaTeX</code> · <code>KOMA-Script</code> · <code>BibLaTeX / Biber</code> · <code>IEEE</code> · <code>VS Code</code></p>
<p align="center"><a href="#schnellstart"><strong>Download &amp; Schnellstart</strong></a> · <a href="#projektstruktur">Projektstruktur</a> · <a href="#beispiel-pdf">PDF-Vorschau</a> · <a href="#einrichtung-mit-ki-unterstützung">KI-Einrichtungshilfe</a> · <a href="#häufige-probleme">Hilfe bei Fehlern</a></p>

> **Inoffizielle studentische Vorlage.** Keine offizielle Veröffentlichung oder Bestätigung der DHBW. Maßgeblich sind die aktuellen Vorgaben des eigenen Studiengangs. Die Vorlage steht unter [Apache License 2.0](LICENSE). Herkunft und Autoren: [NOTICE](NOTICE); Hinweise zu Logos und Rechten: [RIGHTS.md](RIGHTS.md).

## Warum diese Vorlage?

Der Fokus liegt auf dem Schreiben statt auf der Formatierung. Die Vorlage bietet eine bereits eingerichtete Dokumentstruktur mit getrennten Kapiteln, zentralen Metadaten und automatischen Verzeichnissen. Sie enthält keine fachlichen Inhalte einer abgeschlossenen Arbeit. Ausgangspunkt ist ein Praxisbericht aus dem Studiengang Elektrotechnik und Informationstechnik an der DHBW Mannheim; Studiengang, Studienrichtung, Hochschule, Standort und Unternehmen sind jetzt zentral konfigurierbar. Die konkreten Prüfungsanforderungen bleiben je nach Studiengang unterschiedlich.

| Funktion | Beschreibung |
| --- | --- |
| Dokumentlayout | A4, 12 pt, KOMA-Script (`scrreprt`), Zeilenabstand 1,2 im Haupttext |
| Deckblatt | Zentrale Metadaten für Hochschule, Standort, Studiengang und Unternehmen; optionale lokale Logos |
| Dokumentaufbau | Kurzfassung, englischer Abstract, acht vorstrukturierte Kapitel |
| Verzeichnisse | Inhalts-, Abbildungs-, Tabellen- und Abkürzungsverzeichnis |
| Literatur | BibLaTeX mit Biber und IEEE-Zitierstil |
| Technik | Formeln, SI-Einheiten, Tabellen, Abbildungen, Quelltext und Algorithmen |
| Formale Bestandteile | Sperrvermerk, ehrenwörtliche Erklärung, KI-Dokumentation und optionale Anhänge |
| Entwicklung | VS Code, LaTeX Workshop, drei Build-Rezepte und separater `build/`-Ordner |

## Schnellstart

### 1. Vorlage beziehen

Auf der Startseite dieses Repositories **Code → Download ZIP** wählen und die Dateien in einen eigenen Projektordner entpacken. Eine Git-Installation ist dafür nicht nötig. Alternativ **Use this template → Create a new repository** wählen, sofern diese Funktion aktiviert ist.

Alternativ mit Git:

```bash
git clone https://github.com/Philip-Sturm/Unofficial-DHBW-LaTeX-Template.git meine-arbeit
cd meine-arbeit
code .
```

Für eine eigene Arbeit ein separates, entsprechend den Hochschul- und Unternehmensvorgaben geschütztes Projekt verwenden. Keine eigenen vertraulichen Inhalte in dieses Vorlagen-Repository pushen.

### 2. LaTeX und Editor installieren

| System | LaTeX-Distribution |
| --- | --- |
| Windows | [MiKTeX](https://miktex.org/download) oder [TeX Live](https://tug.org/texlive/) |
| Linux | [TeX Live](https://tug.org/texlive/) über die Distribution oder MiKTeX |
| macOS | [MacTeX](https://tug.org/mactex/) |

Zusätzlich empfohlen: [Visual Studio Code](https://code.visualstudio.com/) mit [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop). Die Erweiterung wird beim Öffnen des Projektordners empfohlen. Das Standardrezept verwendet pdfLaTeX und Biber direkt und benötigt weder Latexmk noch Perl. Optional gibt es ein Latexmk-Rezept und ein MiKTeX-Offline-Rezept. Für Latexmk kann bei MiKTeX zusätzlich Perl nötig sein.

Prüfe im Terminal:

```text
pdflatex --version
biber --version
```

### 3. Persönliche Angaben und Layout anpassen

Empfohlen: Kopiere die unten gezeigten Metadaten-Befehle in eine neue Datei `metadata.local.tex` im Hauptverzeichnis und trage dort deine persönlichen Angaben ein. Diese Datei ist von Git ausgeschlossen und überschreibt die Platzhalter aus `metadata.tex`. Die `\newif`-Definitionen bleiben ausschließlich in `metadata.tex`. Alternativ kannst du `metadata.tex` direkt ändern, wenn die Ablage dafür freigegeben ist.

```latex
\ArtDerArbeit{Projektarbeit T2000}
\TitelDerArbeit{[Titel der Arbeit]}
\AutorDerArbeit{[Vorname Nachname]}
\Firma{[Unternehmen]}
\Abteilung{[Abteilung]}
\Kurs{[Kurs]}
\Studiengang{[Studiengang]}
\Studienrichtung{[Studienrichtung]}
\Hochschule{Duale Hochschule Baden-Württemberg}
\Hochschulstandort{[Standort]}
\Matrikelnummer{[Matrikelnummer]}
\FirmenBetreuer{[Betreuer]}
\Bearbeitungszeitraum{[von -- bis]}
\Abgabedatum{[Datum]}
```

Das Deckblatt funktioniert ohne Logos. Bei Bedarf die freigegebenen eigenen PNG-Dateien als `img/company-logo.png` und `img/university-logo.png` ablegen. Sie werden automatisch eingebunden und sind von Git ausgeschlossen. In der aktuellen Version sind keine Firmen- oder Hochschullogos enthalten. Verwende nur Logos, für die du Nutzungsrechte hast.

Optionen in `metadata.tex` oder als einzelne Befehle in `metadata.local.tex`:

```latex
\Sperrvermerkfalse     % Nur bei Bedarf und nach Absprache auf true setzen
\KIDokumentationtrue   % false-Variante: \KIDokumentationfalse
```

### 4. PDF erstellen

Öffne `master.tex` in VS Code und klicke oben rechts im Editor auf den **Play-/Build-Button (▶)**. Alternativ kannst du **LaTeX Workshop: Build LaTeX project** über die Befehlspalette oder mit `Ctrl + Alt + B` starten. Die PDF-Vorschau öffnest du über das Vorschau-Symbol oben rechts, den Befehl **View LaTeX PDF file** oder `Ctrl + Alt + V`. Tastenkombinationen können je nach Betriebssystem und individueller Belegung abweichen. Das Standardrezept führt pdfLaTeX → Biber → pdfLaTeX → pdfLaTeX aus. Das Ergebnis liegt unter `build/master.pdf`. Beim Speichern wird automatisch kompiliert. Über **LaTeX Workshop: Build with recipe** kannst du alternativ den Offline-Build für MiKTeX oder Latexmk auswählen.

Optional mit installiertem Latexmk direkt im Terminal:

```bash
latexmk -pdf -outdir=build master.tex
```

<details>
<summary><strong>Ohne Latexmk oder Perl kompilieren</strong></summary>

Die folgende direkte Build-Sequenz ist auch das Standardrezept der VS-Code-Konfiguration. In PowerShell zuerst `New-Item -ItemType Directory -Force build | Out-Null` ausführen; unter Linux/macOS `mkdir -p build`.

```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build master.tex
biber --output-directory=build master
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build master.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build master.tex
```

Bei MiKTeX kann zusätzlich `--disable-installer` an pdfLaTeX übergeben werden, wenn alle Pakete lokal installiert sind und kein automatischer Download erfolgen soll. Fehlende Pakete ausschließlich über zugelassene Paketquellen beziehen.

</details>

## Beispiel-PDF

Eine neutrale PDF-Vorschau lässt sich mit dem oben beschriebenen Standardrezept aus `master.tex` erstellen. Die Ausgabe `build/master.pdf` wird bewusst nicht automatisch versioniert. Maintainer können eine Vorschau mit dem Skript `scripts/build-preview.py` in einer frischen Kopie ohne persönliche Metadaten oder Logos erzeugen. Falls eine Vorschau unter **Releases** angeboten wird, kann sie dort heruntergeladen werden.

## Projektstruktur

```text
DHBW_LaTeX_Template/
├── .vscode/                  # Editor- und Build-Konfiguration
├── content/                  # Fachliche Kapitel
│   ├── 01_einleitung.tex
│   ├── 02_grundlagen.tex
│   ├── 03_analyse_anforderungen.tex
│   ├── 04_konzept.tex
│   ├── 05_untersuchung.tex
│   ├── 06_umsetzung.tex
│   ├── 07_auswertung.tex
│   └── 08_fazit.tex
├── img/                      # Optionale lokale Logos und Abbildungen
├── master.tex                # Hauptdokument
├── metadata.tex              # Persönliche und projektspezifische Daten
├── config.tex                # Layout und Konfiguration
├── titlepage.tex             # Deckblatt
├── abstract.tex              # Kurzfassung und Abstract
├── acronyms.tex              # Abkürzungsverzeichnis
├── bibliography.bib          # Literaturdatenbank
├── nondisclosurenotice.tex    # Sperrvermerk
├── ewerkl.tex                # Ehrenwörtliche Erklärung
├── ki_dokumentation.tex       # Dokumentation der KI-Nutzung
├── appendix1.tex             # Optionaler Anhang
├── appendix2.tex
├── scripts/                  # Neutrale PDF-Vorschau erzeugen
├── LICENSE                   # Apache License 2.0
├── NOTICE                    # Ursprüngliche Autoren und Mitwirkende
├── .gitignore
└── README.md
```

## Schreiben mit LaTeX

Bearbeite die Kapitel in `content/`. Die Reihenfolge und die Einbindung weiterer Kapitel werden in `master.tex` festgelegt. Nicht benötigte Verzeichnisse und Anhänge können dort auskommentiert werden.

**Abbildungen, Tabellen und Querverweise**

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.8\textwidth]{img/beispiel.png}
  \caption{Beschreibung der Abbildung}
  \label{fig:beispiel}
\end{figure}

Siehe Abbildung~\ref{fig:beispiel}.
```

**Literatur und Zitate**

Literatureinträge gehören in `bibliography.bib`. Beispiel mit fiktiven Daten (vor Verwendung durch eine echte Quelle ersetzen):

```bibtex
@book{beispiel2026,
  author    = {Muster, Max},
  title     = {Beispieltitel},
  year      = {2026},
  publisher = {Beispielverlag}
}
```

Im Kapitel zitieren:

```latex
Eine Aussage mit Quellenbeleg \autocite{beispiel2026}.
```

**Abkürzungen und Einheiten**

In `acronyms.tex` innerhalb der `acronym`-Umgebung ergänzen:

```latex
\acro{SPS}{Speicherprogrammierbare Steuerung}
```

Im Text beispielsweise:

```latex
\ac{SPS} und eine Spannung von \SI{24}{\volt}.
```

## Einrichtung mit KI-Unterstützung

Wenn du noch keine Erfahrung mit LaTeX, Git oder Visual Studio Code hast, kann dich ein KI-Assistent (z. B. ChatGPT, Claude, Gemini oder ein lokal ausgeführtes LLM) interaktiv durch die Einrichtung begleiten. Die Nutzung eines KI-Dienstes ist freiwillig; die Anleitung unter [Schnellstart](#schnellstart) funktioniert auch ohne KI.

**So gehst du vor:**

1. Öffne einen KI-Assistenten deiner Wahl, der nach den Regeln deiner Hochschule und deines Unternehmens genutzt werden darf.
2. Kopiere den vollständigen Prompt aus dem folgenden Textblock und füge ihn in einen neuen Chat ein. Nutze dazu gegebenenfalls das Kopiersymbol des Codeblocks.
3. Beantworte die Rückfragen und führe die vorgeschlagenen Schritte auf deinem Rechner aus. Melde anschließend das Ergebnis oder die erste anonymisierte Fehlermeldung zurück.
4. Arbeite dich bis zum ersten erfolgreichen Build vor. Du kannst denselben Chat später auch zur Fehlerbehebung nutzen.

### Kopierfertiger Prompt für die Einrichtung

<details>
<summary><strong>KI-Prompt anzeigen und kopieren</strong></summary>

```text
Du bist mein geduldiger technischer Tutor für LaTeX, Visual Studio Code
und optional Git. Ich möchte die folgende inoffizielle DHBW-LaTeX-Vorlage
für eine wissenschaftliche Arbeit lokal einrichten:

https://github.com/Philip-Sturm/Unofficial-DHBW-LaTeX-Template

Ziel:
Ich möchte die Vorlage verstehen, bearbeiten und selbstständig als PDF
kompilieren können. Gehe davon aus, dass ich LaTeX-Anfänger bin, sofern
ich nichts anderes angebe. Antworte auf Deutsch.

1. Kläre zuerst meine Ausgangssituation:
   - Welches Betriebssystem und welche Version verwende ich?
   - Ist es mein privater Rechner oder ein verwalteter Firmenrechner?
   - Sind Softwareinstallation, Internetzugriff und Paketdownloads erlaubt?
   - Sind VS Code, eine TeX-Distribution, Biber und gegebenenfalls Git
     bereits installiert?
   - Möchte ich die Vorlage als ZIP herunterladen oder Git verwenden?

2. Prüfe, sofern du auf das Repository zugreifen kannst, zuerst dessen
   README und aktuelle Dateistruktur. Behaupte nicht, Dateien oder
   Webseiten gelesen zu haben, wenn du keinen Zugriff darauf hast.
   In diesem Fall arbeite mit den folgenden bekannten Angaben oder
   bitte mich um relevante öffentliche, nicht vertrauliche Ausschnitte.

   Bekannte Struktur der Vorlage:
   - master.tex: Hauptdokument
   - metadata.tex: zentrale Metadaten und Dokumentoptionen
   - metadata.local.tex: optionale lokale Metadaten (von Git ausgeschlossen)
   - config.tex: Layout und LaTeX-Konfiguration
   - titlepage.tex: Deckblatt
   - content/: einzelne Kapitel
   - bibliography.bib: Literaturdatenbank
   - img/: optionale lokale Logos und Abbildungen
   - .vscode/settings.json: Build-Rezepte für LaTeX Workshop
   - build/master.pdf: erzeugte PDF

3. Erstelle eine Schritt-für-Schritt-Anleitung, die zu meinem
   Betriebssystem und meinen vorhandenen Programmen passt:
   a) Geeignete LaTeX-Distribution und Biber installieren bzw. prüfen.
   b) VS Code und die Erweiterung LaTeX Workshop installieren.
   c) Vorlage herunterladen oder in ein eigenes Repository übernehmen
      und den vollständigen Projektordner öffnen.
   d) Prüfen, ob pdflatex und biber im integrierten Terminal verfügbar sind.
   e) master.tex mit dem vorhandenen Standardrezept
      "PDF + Literatur (pdfLaTeX / Biber)" kompilieren.
   f) PDF-Vorschau öffnen und den erfolgreichen Build kontrollieren.
   g) Eigene Angaben in metadata.local.tex eintragen, ohne sie zu
      versionieren; Kapitel, Quellen und Abbildungen erläutern.
   h) Zeige mir an einem kleinen fiktiven Beispiel, wie ich eine
      Überschrift, eine Formel, eine Tabelle und ein Zitat einfüge
      und die PDF erneut erstelle.

4. Beachte die Build-Konfiguration dieser Vorlage:
   - Standard: pdfLaTeX -> Biber -> pdfLaTeX -> pdfLaTeX.
   - Ausgabeverzeichnis: build/.
   - Der Standard benötigt weder Perl noch Latexmk.
   - Latexmk ist eine optionale Alternative.
   - Ein separates MiKTeX-Offline-Rezept verwendet --disable-installer
     für pdfLaTeX. Es setzt voraus, dass die nötigen Pakete bereits
     installiert sind.
   - Verwende Biber, nicht BibTeX.
   - Ändere die vorhandene Build-Konfiguration nicht ohne Grund.

5. Erkläre mir immer nur einen überschaubaren Arbeitsschritt auf einmal.
   Nenne genaue Menüpfade oder kopierfertige Befehle für mein System.
   Erkläre, was der Befehl bewirkt, welches Ergebnis zu erwarten ist
   und wie ich den Erfolg kontrolliere. Warte auf meine Rückmeldung,
   bevor du mit dem nächsten Schritt fortfährst.
   Überspringe bereits erfolgreich erledigte Schritte.

6. Wenn ein Fehler auftritt:
   - Bitte mich um die erste konkrete Fehlermeldung und gegebenenfalls
     einen anonymisierten Ausschnitt aus build/master.log oder
     build/master.blg.
   - Unterscheide Fehler, Folgefehler und nicht fatale Warnungen.
   - Erkläre die Ursache verständlich und schlage zuerst die kleinste
     sinnvolle Korrektur vor.
   - Prüfe anschließend mit mir, ob die Korrektur funktioniert.
   - Erfinde keine Menüpfade, Paketnamen oder Ergebnisse. Wenn du
     unsicher bist, weise darauf hin und verweise auf die Dokumentation.

7. Datenschutz und sichere Einrichtung:
   - Frage nicht nach Passwörtern, Tokens, Matrikelnummern, internen
     Dokumenten oder vertraulichen Projektinhalten.
   - Verwende nur fiktive Beispieldaten. Bitte mich, Fehlermeldungen,
     Screenshots und Dateipfade vor dem Teilen zu anonymisieren.
   - Erkläre, dass eine private GitHub-Ablage nicht automatisch für
     betriebliche Daten zugelassen ist.
   - Bei Firmenrechnern: Keine Sicherheitsrichtlinien umgehen,
     Zertifikatsprüfung deaktivieren oder nicht genehmigte Software
     installieren. Schlage nur freigegebene Installationswege vor.
   - Frage vor Befehlen nach, die Dateien löschen, Systemeinstellungen
     verändern oder Daten veröffentlichen. Erkläre die Auswirkungen.

8. Zum Abschluss:
   Erstelle eine kurze Checkliste, mit der ich selbstständig prüfen
   kann, ob die Installation funktioniert, die PDF aktuell ist,
   das Literaturverzeichnis aufgebaut wird und meine persönlichen
   Daten nicht versehentlich in Git gelangen.

Beginne jetzt mit den Fragen zu meiner Ausgangssituation. Gib noch
keine vollständige Installationsanleitung aus, bevor du meine
Umgebung kennst.
```

</details>

> **Hinweis zum Einsatz von KI:** KI-generierte Anleitungen können fehlerhaft oder veraltet sein. Prüfe insbesondere Installationsbefehle und Paketnamen anhand der verlinkten Originaldokumentation. Verwende nur zulässige Dienste und teile keine vertraulichen Daten, keine persönlichen Metadaten und keine vollständigen betrieblichen Arbeiten. Die Nutzung von KI bei der wissenschaftlichen Arbeit ist von der technischen Einrichtung zu unterscheiden; beachte die geltenden Vorgaben deines Studiengangs, deiner Betreuung und deines Unternehmens zur Zulässigkeit und Dokumentation der tatsächlichen KI-Nutzung (siehe auch `ki_dokumentation.tex`).

## Häufige Probleme

Du musst nicht jede Warnung verstehen, um mit LaTeX anfangen zu können. Suche zuerst nach deiner konkreten Fehlermeldung (Strg+F im Browser). Die folgenden Lösungen sind auf diese Vorlage mit pdfLaTeX, BibLaTeX/Biber und dem Ausgabeverzeichnis `build/` abgestimmt.

### Erste Hilfe: In fünf Schritten zum Fehler

1. Öffne den **gesamten Projektordner** in VS Code (nicht nur eine einzelne Kapiteldatei) und speichere alle Änderungen.
2. Öffne `master.tex`. Wähle über die Befehlspalette (`Ctrl+Shift+P`, auf macOS `Cmd+Shift+P`) **LaTeX Workshop: Build with recipe** und anschließend **PDF + Literatur (pdfLaTeX / Biber)**.
3. Bei einem Fehler: Öffne das Ausgabe-Fenster (View → Output / Ansicht → Ausgabe), wähle den LaTeX-Workshop-Ausgabekanal und lies die **erste tatsächliche Fehlermeldung**. Die Datei `build/master.log` enthält das LaTeX-Protokoll; `build/master.blg` enthält das Biber-Protokoll, sofern der jeweilige Schritt gestartet wurde.
4. Behebe zunächst diesen ersten Fehler. Spätere Meldungen sind häufig Folgefehler. Bei einer Dateiangabe wie `content/01_einleitung.tex:42` liegt der Fehler häufig in oder vor Zeile 42.
5. Baue erneut vollständig. Wenn das Problem nach Änderungen an Quellen oder Paketen bestehen bleibt, bereinige die Hilfsdateien wie [unten beschrieben](#hilfsdateien-bereinigen).

> **Wichtig:** Eine vorhandene PDF bedeutet nicht zwingend, dass der letzte Build erfolgreich war. Bei einem abgebrochenen Build kann noch die alte PDF angezeigt werden.

### Installation, Pakete und VS Code

| Fehlermeldung / Symptom | Was tun? |
| --- | --- |
| `pdflatex is not recognized` / `command not found` / `spawn pdflatex ENOENT` | TeX-Distribution installieren. Prüfen, ob `pdflatex --version` im integrierten Terminal funktioniert. Nach der Installation VS Code vollständig schließen und neu starten. Falls nötig den von der Distribution vorgesehenen PATH-Eintrag prüfen. |
| `spawn biber ENOENT` / `biber: command not found` | Biber über dieselbe TeX-Distribution installieren; danach `biber --version` prüfen. |
| `latexmk: command not found` / `perl not found` | Das Standardrezept **PDF + Literatur (pdfLaTeX / Biber)** nutzen. Perl und Latexmk sind dafür nicht erforderlich. |
| `File 'scrreprt.cls' not found` | KOMA-Script fehlt. Bei MiKTeX das Paket `koma-script` installieren; bei TeX Live die entsprechende Paketgruppe bzw. das Paket über den zuständigen Paketmanager installieren. |
| `File '… .sty' not found` | Das zugehörige LaTeX-Paket fehlt. Den Dateinamen aus der Fehlermeldung ermitteln und das Paket über die TeX-Distribution installieren. Dateiname und Paketname müssen nicht identisch sein. |
| `File 'ieee.bbx' not found` / `Style 'ieee' not found` | Das Paket `biblatex-ieee` installieren. |
| `Unknown option` bei einem unveränderten Template / undefinierte Paketbefehle | TeX-Distribution und Pakete auf einen zusammenpassenden Stand aktualisieren. Nicht wahllos Optionen entfernen. |
| Kein TeX-Symbol / keine Build-Funktion in VS Code | Die Erweiterung **LaTeX Workshop** installieren bzw. aktivieren und `master.tex` öffnen. |
| `Cannot find LaTeX root file` | Den Projektordner öffnen und `master.tex` als Hauptdatei bauen. Kapiteldateien sind keine eigenständigen Dokumente. |
| `File 'content/… .tex' not found` | ZIP vollständig entpacken, Unterordner beibehalten und Dateiname/`\input`-Pfad kontrollieren. |
| `Ctrl + Alt + B` bzw. `Ctrl + Alt + V` funktioniert nicht | Den Build- bzw. Vorschau-Button oben rechts oder die Befehlspalette verwenden. Unter **Preferences: Open Keyboard Shortcuts** (`Ctrl+K`, anschließend `Ctrl+S`) nach `LaTeX Workshop` suchen und bei Bedarf die Belegung ändern. Andere Programme können Tastenkombinationen ebenfalls abfangen. |
| Das Rezept fehlt in der Auswahl | Prüfen, ob `.vscode/settings.json` beim Download mitgekommen ist und VS Code den richtigen Ordner als Workspace geöffnet hat. |
| Automatischer Build startet zu oft | In der lokalen Workspace-Konfiguration `"latex-workshop.latex.autoBuild.run": "never"` setzen. Manuell über die Befehlspalette bauen. |

#### Prüfen, welche TeX-Installation wirklich verwendet wird

Im integrierten VS-Code-Terminal:

```text
pdflatex --version
biber --version
```

Unter Windows (PowerShell):

```powershell
Get-Command pdflatex,biber -All
```

Unter Linux/macOS:

```bash
command -v pdflatex
command -v biber
```

Wenn mehrere Distributionen installiert sind, sicherstellen, dass pdfLaTeX, Biber und die zugehörigen Pakete zur selben Installation gehören. Bei einer zentral verwalteten TeX-Live-Installation die Paketverwaltung der Linux-Distribution verwenden; bei einer separat installierten TeX-Live-Distribution deren `tlmgr`. Keine Paketmanager für dieselbe Installation mischen.

### MiKTeX auf Windows und Firmenrechnern

| Fehlermeldung / Symptom | Was tun? |
| --- | --- |
| Paketinstallation startet nicht / fehlende Pakete | MiKTeX Console öffnen, Updates prüfen und fehlende Pakete im Bereich Packages installieren. Online-Paketinstallation nur nutzen, wenn sie im jeweiligen Netzwerk erlaubt ist. |
| `Couldn't resolve host` / `Connection timed out` / `SSL certificate problem` | Erreichbarkeit des freigegebenen Paketservers prüfen. Bei Proxy-, Zertifikats- oder Netzwerksperren die IT kontaktieren; keine Zertifikatsprüfung deaktivieren. |
| Paketdatenbank ist gesperrt / `The process cannot access the file` | Laufende Builds beenden, PDF-Viewer und weitere MiKTeX-Instanzen schließen, gegebenenfalls den Rechner neu starten. Updates nicht parallel zu einem Build ausführen. |
| Adminrechte fehlen | Freigegebene Benutzerinstallation oder Softwareverteilung des Unternehmens nutzen. Wenn MiKTeX systemweit installiert ist, notwendige administrative Updates durch die IT vornehmen lassen. |
| `--disable-installer` wird nicht erkannt | Das MiKTeX-Offline-Rezept nur mit MiKTeX verwenden. Bei TeX Live das Standardrezept wählen. |
| Offline-Build meldet fehlende `.sty`- oder `.cls`-Dateien | Die benötigten Pakete zuerst aus einem freigegebenen lokalen Repository installieren. Der Offline-Build verhindert automatische Paketinstallation; er ersetzt sie nicht. |

<details>
<summary><strong>MiKTeX ohne Internetzugriff: lokales Paketrepository vorbereiten</strong></summary>

Falls der Firmenrechner keine Verbindung zu den MiKTeX-Paketservern herstellen darf, ist ein **lokales Paketrepository** eine mögliche, mit der IT abzustimmende Lösung.

1. Auf einem dafür zugelassenen Rechner mit Internetzugriff und installiertem `miktexsetup` einen vollständigen Paketbestand herunterladen. Beispiel für Linux/macOS:

   ```bash
   miktexsetup --verbose --local-package-repository="$HOME/MiKTeX-Repository" --package-set=complete download
   ```

   Unter Windows mit dem entsprechenden MiKTeX-Setup-Werkzeug einen lokalen Paketordner anlegen; siehe die [offizielle Anleitung](https://miktex.org/howto/local-repository). Ein vollständiges Repository benötigt mehrere GB Speicherplatz. Die Dauer und Größe variieren.

2. Das vollständige Repository einschließlich Paketdatenbanken und Metadaten über einen **vom Unternehmen freigegebenen** Übertragungsweg bereitstellen. Keine Unternehmensrichtlinien umgehen.
3. In MiKTeX Console das lokale Verzeichnis als Paketquelle auswählen.
4. Updates und erforderliche Pakete aus dieser Quelle installieren. Bei einer gemeinsamen Installation den durch die IT vorgesehenen Benutzermodus bzw. Administratormodus beachten.
5. In VS Code **LaTeX Workshop: Build with recipe → MiKTeX offline (ohne Paketinstallation)** wählen.

Das Rezept verwendet `--disable-installer` für pdfLaTeX. Es funktioniert nur, wenn bereits alle benötigten Pakete und Biber vorhanden sind; es ist keine Garantie für einen vollständig netzwerkisolierten Rechner.

Offizielle Hilfe: [MiKTeX Console](https://miktex.org/howto/miktex-console) · [Lokales Paketrepository](https://miktex.org/howto/local-repository) · [MiKTeX FAQ](https://miktex.org/faq).

</details>

### Literaturverzeichnis, Zitate und Biber

| Fehlermeldung / Symptom | Was tun? |
| --- | --- |
| Zitate erscheinen als `[?]`, Fragezeichen oder als Schlüssel | Prüfe, ob der Schlüssel exakt mit dem Eintrag in `bibliography.bib` übereinstimmt. Vollständigen Build mit Biber ausführen. |
| Literaturverzeichnis ist leer | Nur zitierte Quellen werden normalerweise ausgegeben. Mindestens eine echte Quelle mit `\autocite{schluessel}` zitieren. Zum vorübergehenden Test können alle Einträge über `\nocite{*}` ausgegeben werden. Vor der Abgabe prüfen, ob dies erwünscht ist. |
| `Please (re)run Biber` | Standardrezept vollständig ausführen; nicht nur einmal pdfLaTeX starten. |
| `Cannot find 'master.bcf'` | Zuerst muss pdfLaTeX erfolgreich laufen. Bei dieser Vorlage liegt die BCF-Datei in `build/`. Biber aus dem Projektordner mit `biber --output-directory=build master` aufrufen. |
| `Found biblatex control file version … expected …` | BibLaTeX und Biber sind nicht kompatibel. Beide über dieselbe Distribution gemeinsam aktualisieren, anschließend Hilfsdateien bereinigen und neu bauen. |
| `BibTeX subsystem: … syntax error` | Auch Biber liest BibTeX-formatierte `.bib`-Dateien. Den in `build/master.blg` genannten Eintrag auf fehlende Kommata, Klammern oder ungültige Zeichen prüfen. |
| `Duplicate entry key` | Jeden Literatur-Schlüssel nur einmal verwenden, auch wenn dieselbe Quelle mehrfach zitiert wird. |
| Literaturformat entspricht nicht den Vorgaben | In `master.tex` die BibLaTeX-Option `style=ieee` anpassen, falls dein Studiengang einen anderen Stil verlangt. Das dazugehörige Paket muss installiert sein. |

### Typische Fehler beim Schreiben

| Fehlermeldung | Ursache und Lösung |
| --- | --- |
| `Undefined control sequence` | Ein Befehl ist falsch geschrieben oder das zugehörige Paket fehlt. Den ersten unbekannten Befehl in der Fehlermeldung prüfen. |
| `Missing $ inserted` | Mathematikzeichen außerhalb des Mathemodus, z. B. `_` oder `^`. Formeln mit `$...$` oder `\( ... \)` schreiben; einen normalen Unterstrich mit `\_`. |
| `Extra alignment tab has been changed to \cr` / `Misplaced alignment tab character &` | In Tabellen stimmt häufig die Anzahl der Spalten nicht. Im normalen Text `\&` statt `&` verwenden. |
| `Runaway argument` / `File ended while scanning use of …` | Eine geschweifte Klammer oder ein Befehlsargument fehlt. Auch die Zeilen vor der angegebenen Fehlerstelle überprüfen. |
| `\begin{…} ended by \end{…}` | Umgebungen nicht korrekt geschlossen oder verschachtelt. Namen von `\begin` und `\end` vergleichen. |
| `Unicode character … not set up for use with LaTeX` | Ein kopiertes Zeichen wird von pdfLaTeX nicht unterstützt. Beispielsweise `\(\mu\)` für ein mathematisches µ verwenden oder die passende LaTeX-Schreibweise wählen. Dateien als UTF-8 speichern. |
| `Command … already defined` | Ein Befehl oder eine Definition wird mehrfach geladen. Bei `metadata.local.tex` nur Metadatenbefehle und Schalter übernehmen, nicht nochmals `\newif` definieren. |
| `Label(s) may have changed` / `There were undefined references` | Vollständigen Build wiederholen; bei fortbestehendem Fehler prüfen, ob `\label` und `\ref` exakt denselben Schlüssel verwenden. |
| `Label … multiply defined` | Jede Marke für eine Abbildung, Tabelle oder Gleichung eindeutig benennen. |
| `Overfull \hbox` | Eine Zeile, Tabelle oder Grafik ist zu breit. PDF an der betroffenen Stelle prüfen, z. B. lange URLs umbrechen oder Tabellenspalten anpassen. |
| `Underfull \hbox` | LaTeX kann eine Zeile nicht optimal füllen. PDF prüfen; nicht jede Meldung erfordert eine Änderung. |

<details>
<summary><strong>Sonderzeichen richtig schreiben</strong></summary>

| Gewünschtes Zeichen | LaTeX-Eingabe im normalen Text |
| --- | --- |
| % | `\%` |
| & | `\&` |
| _ | `\_` |
| # | `\#` |
| $ | `\$` |
| { und } | `\{` und `\}` |
| Backslash | `\textbackslash{}` |
| ^ | `\textasciicircum{}` |
| ~ | `\textasciitilde{}` |

Ein ungeschütztes `%` leitet einen Kommentar ein; der Rest der Zeile wird ignoriert. Für URLs `\url{https://example.com}` verwenden. Für technische Größen bietet sich `siunitx` an, beispielsweise `\SI{24}{\volt}`.

</details>

### PDF, Layout und Abbildungen

| Problem | Lösung |
| --- | --- |
| Keine PDF vorhanden | Zuerst den Build-Status prüfen; die Ausgabe liegt unter `build/master.pdf`. Bei einem Fehler das Protokoll lesen. |
| PDF zeigt einen alten Stand | Datei speichern, erfolgreichen Build abwarten, richtige PDF öffnen. Externe Viewer bei Bedarf schließen und erneut öffnen. |
| `I can't write on file 'master.pdf'` | Prüfen, ob ein PDF-Viewer die Datei sperrt, das Ausgabeverzeichnis beschreibbar ist oder ein anderer Build läuft. |
| Deckblatt zeigt noch Platzhalter | `metadata.local.tex` kontrollieren: Sie überschreibt `metadata.tex`. Den Dateinamen und Speicherort prüfen, insbesondere die Endung unter Windows. |
| Logo fehlt | Logos sind optional. Freigegebene PNG-Dateien exakt als `img/company-logo.png` bzw. `img/university-logo.png` ablegen. |
| `File 'img/…' not found` | Pfad relativ zum Projektordner, Dateiendung und Groß-/Kleinschreibung prüfen. |
| `Unknown graphics extension .svg` / `.eps` | Für den Standardbuild mit pdfLaTeX vorzugsweise PDF, PNG oder JPEG verwenden. Vektorgrafiken bei Bedarf als PDF exportieren. |
| Bild steht auf einer anderen Seite | Abbildungen und Tabellen sind normalerweise Gleitobjekte. `[htbp]` bietet LaTeX mehrere Platzierungsoptionen. Nicht jede Abbildung mit Gewalt an einer Stelle fixieren. |
| Abbildung oder Tabelle ist zu breit | Grafik mit `width=\linewidth` oder kleiner skalieren; Tabellen z. B. über `tabularx` mit flexiblen Spalten setzen. |
| Abbildungsverzeichnis / Tabellenverzeichnis leer | Nur beschriftete Abbildungen bzw. Tabellen (mit `\caption`) werden eingetragen. Erneut vollständig bauen. Nicht benötigte Verzeichnisse in `master.tex` auskommentieren. |
| Abkürzungsverzeichnis leer oder Kürzel unbekannt | Abkürzungen innerhalb der `acronym`-Umgebung in `acronyms.tex` definieren; im Text z. B. `\ac{SPS}` verwenden. |
| Ungewollte Sperrvermerk- oder KI-Seite | Schalter `\Sperrvermerkfalse` bzw. `\KIDokumentationfalse` in den Metadaten setzen, sofern dies den tatsächlichen Anforderungen entspricht. |
| Warnung zu KOMA-Script und tocloft | Die aktuelle Vorlage verwendet die KOMA-Script-eigenen Verzeichnisse ohne `tocloft`. Falls die Meldung erscheint, prüfe, ob du eine ältere Version verwendest oder das Paket selbst eingebunden hast. |
| Leere Kapitel in der PDF | Absichtlicher Ausgangszustand. Inhalte in `content/` ergänzen oder nicht benötigte `\input`-Zeilen in `master.tex` auskommentieren. |

### Hilfsdateien bereinigen

Hilfsdateien aus früheren Builds können nach Änderungen an Paketen, Zitatstilen oder der Dokumentstruktur Probleme verursachen. Zuerst laufende Builds beenden und wichtige Protokolle sichern.

In VS Code über die Befehlspalette **LaTeX Workshop: Clean up auxiliary files** ausführen. Anschließend wieder das vollständige Standardrezept starten.

Wenn das nicht genügt, kannst du den ausschließlich für generierte Dateien vorgesehenen Ordner `build/` entfernen. **Nur** im Projektordner ausführen und vorher sicherstellen, dass darin keine eigenen Dateien gespeichert sind.

Windows (PowerShell):

```powershell
Remove-Item -LiteralPath .\build -Recurse -Force
New-Item -ItemType Directory -Force build | Out-Null
```

Linux/macOS:

```bash
rm -r -- ./build
mkdir -p build
```

Der Löschbefehl ist nur nötig, wenn der Ordner existiert. `master.tex`, `metadata.local.tex`, `content/`, `img/` und `bibliography.bib` nicht löschen. Danach neu kompilieren.

### Git und persönliche Daten

| Problem | Lösung |
| --- | --- |
| `git` oder `code` wird nicht erkannt | Git bzw. VS Code installieren und das Terminal neu öffnen. Ohne Git funktioniert auch der ZIP-Download; ohne `code`-Befehl lässt sich der Ordner über das VS-Code-Menü öffnen. |
| ZIP enthält keinen `.git`-Ordner | Normal: Ein ZIP-Download enthält keine Git-Historie. Für Versionsverwaltung ein eigenes, zugelassenes Repository verwenden. |
| Persönliche Metadaten oder Logos tauchen in Git auf | `git status --short` und `git check-ignore -v metadata.local.tex img/company-logo.png img/university-logo.png` prüfen. Bereits versionierte Dateien werden durch `.gitignore` nicht nachträglich entfernt. |
| Persönliche Datei wurde bereits committet | Nicht öffentlich pushen. Die lokale Datei kann mit `git rm --cached -- metadata.local.tex` aus dem nächsten Commit entfernt werden; sie bleibt aber in früheren Commits. Bei bereits veröffentlichten vertraulichen Daten unverzüglich die zuständige Stelle kontaktieren und die Historie nach den [GitHub-Hinweisen](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) bereinigen lassen. |

**Achtung:** Auch eine private GitHub-Ablage ist nicht automatisch für betriebliche Inhalte freigegeben. Die `.gitignore` schützt nur die darin eingetragenen unversionierten Dateien, nicht deine gesamten Kapitel und Abbildungen. Vor jedem Commit die vorgemerkten Dateien kontrollieren.

### Wenn das Problem weiterhin besteht

Prüfe zunächst, ob sich die unveränderte Vorlage in einem separaten, frischen Projektordner kompilieren lässt. So kannst du zwischen einem Installationsproblem und einem Fehler im eigenen Dokument unterscheiden.

Wenn du einen reproduzierbaren Fehler in der Vorlage vermutest, kannst du ein Issue im Repository eröffnen. Hilfreich sind:

- Betriebssystem und TeX-Distribution inklusive Versionsangaben.
- Verwendetes Build-Rezept und VS-Code-/LaTeX-Workshop-Version.
- Erste konkrete Fehlermeldung sowie ein kurzer anonymisierter Ausschnitt des relevanten Protokolls.
- Schritte, mit denen sich der Fehler in der neutralen Vorlage reproduzieren lässt.

Keine vollständigen Arbeiten, persönlichen Metadaten, internen Firmenpfade oder vertraulichen Logs hochladen.

Weiterführende Hilfe: [LaTeX Workshop – Kompilierung und Build-Rezepte](https://github.com/James-Yu/LaTeX-Workshop/wiki/Compile) · [MiKTeX-Hilfe](https://miktex.org/faq) · [TeX Live](https://tug.org/texlive/) · [TeX Stack Exchange](https://tex.stackexchange.com/).

## Vor der Abgabe

- [ ] Aktuelle Anforderungen des Studiengangs und der Betreuung prüfen.
- [ ] Deckblatt, Angaben, Gliederung und Zitierstil kontrollieren.
- [ ] Sperrvermerk, Eigenständigkeitserklärung und KI-Dokumentation mit den geltenden Vorgaben abgleichen.
- [ ] Sichtbare Platzhalter und nicht benötigte Verzeichnisse entfernen; TODO-Kommentare in den Quelldateien prüfen.
- [ ] Quellen, Querverweise und PDF-Ausgabe vollständig kontrollieren.
- [ ] Vertrauliche Inhalte ausschließlich in freigegebenen Systemen speichern.

## Herkunft, Rechte und Mitarbeit

Die ursprünglichen Autoren sind Prof. Dr. Bernhard Drabant, Prof. Dr. Dennis Pfisterer und Prof. Dr. Julian Reichwald. Die vollständigen übernommenen Autoren- und Mitwirkendenhinweise stehen in [NOTICE](NOTICE); die studentische Bearbeitung und Pflege erfolgen durch Philip Sturm. Diese eigenständige Variante basiert auf einer älteren Fassung von [pfisterer/DHBW_LaTeX_Template](https://github.com/pfisterer/DHBW_LaTeX_Template). Für neue Entwicklungen lohnt sich auch ein Blick auf die dortige Version 2.0.

Die Weiterverbreitung der bearbeiteten Vorlage unter Apache 2.0 wurde schriftlich gestattet. Der vollständige Lizenztext steht in [LICENSE](LICENSE). Die Lizenz umfasst keine fremden Logos oder Markenrechte. Es werden keine Firmen- oder Hochschullogos mitgeliefert. Weitere Hinweise stehen in [RIGHTS.md](RIGHTS.md).

Verbesserungsvorschläge können über **Issues** in diesem Repository eingebracht werden. Bitte dabei keine persönlichen oder betrieblich vertraulichen Dokumente veröffentlichen.

---
<p align="center">Inoffizielle studentische Vorlage · Keine offizielle Veröffentlichung der DHBW</p>
