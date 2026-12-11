<h1 align="center">Inoffizielle DHBW-LaTeX-Vorlage</h1>
<p align="center"><strong>Eine studentisch gepflegte, modulare Vorlage für wissenschaftliche Arbeiten an der DHBW</strong></p>
<p align="center">Praxisberichte · Projektarbeiten · Studienarbeiten · Bachelorarbeiten</p>
<p align="center"><a href="LICENSE"><img alt="Lizenz: Apache 2.0" src="https://img.shields.io/badge/License-Apache%202.0-blue.svg"></a></p>
<p align="center"><code>LaTeX</code> · <code>KOMA-Script</code> · <code>BibLaTeX / Biber</code> · <code>IEEE</code> · <code>VS Code</code></p>
<p align="center"><a href="#schnellstart"><strong>Download &amp; Schnellstart</strong></a> · <a href="#projektstruktur">Projektstruktur</a> · <a href="#beispiel-pdf">PDF-Vorschau</a></p>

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

Öffne `master.tex` in VS Code und starte **LaTeX Workshop: Build LaTeX project** (`Ctrl + Alt + B`). Die PDF-Vorschau öffnest du mit `Ctrl + Alt + V`. Das Standardrezept führt pdfLaTeX → Biber → pdfLaTeX → pdfLaTeX aus. Das Ergebnis liegt unter `build/master.pdf`. Beim Speichern wird automatisch kompiliert. Über **LaTeX Workshop: Build with recipe** kannst du alternativ den Offline-Build für MiKTeX oder Latexmk auswählen.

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

## Häufige Probleme

| Problem | Lösung |
| --- | --- |
| `scrreprt.cls not found` | KOMA-Script installieren (`koma-script` in MiKTeX). |
| `latexmk` oder Perl fehlt | Das Standardrezept mit pdfLaTeX und Biber verwenden. |
| Literaturverzeichnis ist leer | Echte Quellen in `bibliography.bib` eintragen, zitieren und mit Biber kompilieren. |
| Verweise zeigen `??` | Erneut vollständig kompilieren. |
| Logos fehlen | Kein Fehler: Logos sind optional. Bei Bedarf die zulässigen PNG-Dateien in `img/` ablegen. |
| MiKTeX-Paketserver nicht erreichbar | Ein durch die IT freigegebenes [lokales Paketrepository](https://miktex.org/howto/local-repository) verwenden. |
| Paketdatenbank ist gesperrt | Andere MiKTeX-Prozesse und laufende Builds beenden, gegebenenfalls neu starten. |

Leere Kapitel und Verzeichnisse sind im Ausgangszustand beabsichtigt.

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
