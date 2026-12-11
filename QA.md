# Qualitätssicherung – Release-Kandidat v1.0.0

Testdatum: 11.12.2026  
Geprüfter LaTeX-Quellstand: `14609a0c44bc9960f7cb36fde647dc33d56b9fe8`.

Testumgebung: Linux, pdfTeX 1.40.26 (TeX Live), Biber 2.20, Latexmk, Python 3, Git. Die lokalen 19 LaTeX-/BibLaTeX-Dateien wurden anhand ihrer Git-Blob-Hashes mit dem Repository abgeglichen. Der Python-Vorschau-Builder und die .gitignore stimmen ebenfalls mit den versionierten Dateihashes überein.

| Prüfung | Ergebnis |
| --- | --- |
| pdfLaTeX → Biber → pdfLaTeX → pdfLaTeX | Erfolgreich, 17 Seiten A4 |
| Latexmk (pdfLaTeX) | Erfolgreich |
| IEEE-Zitat und Bibliografie mit fiktiver Quelle | Erfolgreich |
| Tabellen-Querverweis, mathematische Mengensymbole, SI-Einheiten | Erfolgreich |
| Lokale Metadaten überschreiben Platzhalter | Erfolgreich |
| Sperrvermerk aktivieren / KI-Dokumentation deaktivieren | Erfolgreich |
| Vorschau-Builder mit lokaler Testmetadatendatei | Erfolgreich, lokale Daten nicht übernommen |
| .gitignore für lokale Metadaten, Logos, Build-PDF | Erfolgreich |
| PDF-Deckblatt und Inhaltsverzeichnis | Visuell geprüft |
| PDF-Metadaten | Neutrale Platzhalter |
| Original-LICENSE | Identischer Git-Blob wie Upstream v2.0.0 |
| NOTICE | Originalhinweise vollständig erhalten, Bearbeiter ergänzt |

Die Testdaten wurden ausschließlich lokal eingesetzt und sind kein Bestandteil des Repositories. Leere Kapitel und Verzeichnisse sind beabsichtigt. Nicht fatale Warnungen: KOMA-Script/tocloft, eine Overfull- und eine Underfull-Hbox sowie leeres Literaturverzeichnis und ungenutzte Caption-Einstellungen in der neutralen Vorlage. Das Deckblatt ist visuell unauffällig. Die VS-Code-Konfiguration ist vorhanden, aber die GUI-Rezepte und MiKTeX-Offline-Variante sind in dieser Prüfung nicht tatsächlich ausgeführt worden. macOS und Overleaf wurden ebenfalls nicht getestet.

Die PDF ist keine geprüfte offizielle DHBW-Vorlage oder PDF/A-Bestätigung. Vor Public erfolgt die manuelle Freigabe durch den Maintainer. Die neutrale Vorschau kann mit `python scripts/build-preview.py` reproduziert und beim Release als Anhang bereitgestellt werden.
