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

## Windows-Abnahme des bisherigen Quellstands (Nutzerbestätigung)

| Prüfung | Ergebnis |
| --- | --- |
| VS Code: Standard-Build über Play-Button | Bestanden |
| MiKTeX-Offline-Rezept | Bestanden |
| Lokale Metadaten, Sperrvermerk und KI-Schalter | Bestanden |
| IEEE-Literaturverzeichnis mit fiktiver Quelle | Bestanden |
| metadata.local.tex nicht in Git-Änderungen gelistet | Bestanden |

Die Tastenkombination Ctrl+Alt+B funktionierte in der getesteten Umgebung nicht. Die README beschreibt den Play-Button und die Befehlspalette als Alternativen. Die Testdaten wurden laut Nutzer nicht committet.

## Regressionstest der finalen LaTeX-Korrekturen (Linux)

Erneuter sauberer Build mit pdfLaTeX und Biber: 17 Seiten A4, neutrale Platzhalter. Im letzten LaTeX-Lauf bleibt ausschließlich die erwartete Warnung über die leere Bibliografie. KOMA/tocloft, unbenutzte Caption-Optionen sowie die zuvor gemeldeten Overfull- und Underfull-Hbox-Warnungen treten nicht mehr auf.

Zusätzlicher Test mit fiktiven lokalen Metadaten, langen Titeln und Firmennamen, zwei künstlichen Testlogos, Zitat, Formel, SI-Einheit, Tabelle, Abbildung, aktiviertem Sperrvermerk und Anhang: erfolgreich, keine LaTeX-Warnungen im letzten Lauf. Inhalts-, Abbildungs- und Tabellenverzeichnisse sowie Quellenverzeichnis und Anhang wurden überprüft. Deckblatt und Inhaltsverzeichnis visuell kontrolliert. Die Testdateien wurden nicht veröffentlicht.

Die folgenden Git-Blob-Hashes entsprechen den lokal getesteten korrigierten Dateien:

| Datei | SHA-1 |
| --- | --- |
| master.tex | cbbba2a32c632a2f7a9e7b50ba5ef9c9e027cf1c |
| config.tex | 7b28f976ee1417fb8a77775e9331df51f11c2f00 |
| titlepage.tex | bb85bbf44b01d38272e7650634ab457be05ad6b5 |
| ewerkl.tex | 7cbbeca157cf808be1eb26fe5028d0bacc4a588d |

## Finaler Windows/MiKTeX-Regressionsbuild (Nutzerbestätigung)

Am 11.12.2026 bestätigte der Maintainer den erfolgreichen Build des korrigierten Quellstands `23dcf3c14bc84de712a42c9fb9467d39e6086ad6` unter Windows. Als einzige verbleibende Meldung wurde die leere Bibliografie genannt. Das ist bei einer neutralen Vorlage ohne zitierte Quellen erwartungsgemäß und kein fataler Fehler. Die zuvor gemeldeten Layout- und Paketwarnungen wurden nicht mehr beobachtet.

Die abschließenden Linux- und Windows-Funktionstests sind damit bestanden. Offen sind die manuelle Veröffentlichung, die Kontrolle der administrativen GitHub-Einstellungen sowie die Prüfung des öffentlichen Downloads nach Freigabe. macOS und Overleaf wurden weiterhin nicht getestet.
