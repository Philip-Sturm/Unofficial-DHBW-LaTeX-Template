# Veröffentlichung vorbereiten – Maintainer-Checkliste

Der aktuelle Stand ist ein privater Release-Kandidat. Die ursprüngliche Entwicklungshistorie enthält gelöschte Logo-Dateien und darf nicht ungeprüft veröffentlicht werden.

## Sauberes Veröffentlichungs-Repository

1. Im bisherigen privaten Repository **Use this template → Create a new repository** wählen (kein Fork).
2. Name: `Unofficial-DHBW-LaTeX-Template`, Sichtbarkeit: **Private**. **Include all branches** ausgeschaltet lassen.
3. Das neue Repository unter **Settings → General → Template repository** ebenfalls als Vorlage markieren. Beschreibung: „Inoffizielle, modulare LaTeX-Vorlage für wissenschaftliche Arbeiten an der DHBW“.
4. Prüfen, dass der neue Verlauf mit einem Initial-Commit startet, keine alten Logo-Dateien, privaten Metadaten, alten Releases oder weiteren Referenzen vorhanden sind und alle Dateien dem geprüften Stand entsprechen. Das alte Repository bleibt privat.
5. Die Beispiel-PDF im neuen Repository erstellen: `python scripts/build-preview.py` (Python 3, Git, pdfLaTeX und Biber erforderlich; unter Windows ggf. `py -3` verwenden). Das Skript verwendet ausschließlich den versionierten Stand von HEAD und schreibt die PDF außerhalb des Repositories. Die PDF kann nach Freigabe als Release-Anhang hochgeladen werden.

[GitHub: Repository aus einer Vorlage erstellen](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)

## Rechtliche Freigabe (vor Public)

- [ ] Schriftliche Zustimmung der erforderlichen Rechteinhaber zur öffentlichen Weiterverbreitung der bearbeiteten Vorlage eingeholt.
- [ ] Zulässige Lizenz und etwaige Auflagen für Originalvorlage und Bearbeitung schriftlich geklärt.
- [ ] `LICENSE` mit der vereinbarten Lizenz hinzugefügt; nötige Copyright- und Autorenhinweise erhalten.
- [ ] `RIGHTS.md` auf bestätigte Rechte/Lizenz aktualisiert; keine privaten Freigabe-E-Mails veröffentlichen.
- [ ] README enthält weiterhin den Hinweis „inoffiziell“; Freigabestatus und Downloadhinweise stimmen.
- [ ] Neutrale Beispiel-PDF erneut geprüft, keine Firmen-/Hochschullogos oder persönlichen Angaben; Rechte für Veröffentlichung geklärt.
- [ ] Keine unzulässigen Inhalte in Dateien, Historie, Branches, Tags, Releases oder sonstigen öffentlichen Referenzen.
- [ ] Vollständige Kompilierung im neuen Repository getestet.
- [ ] Erst jetzt **Settings → General → Danger Zone → Change repository visibility → Public**.
- [ ] Optional: Release `v1.0.0` mit neutraler Beispiel-PDF erstellen und öffentliche Download-/Template-Funktion ohne Anmeldung prüfen.

Bei einer Ablehnung oder unklaren Freigabe bleibt das Repository privat; keine eigene Lizenz für fremde Teile vergeben.
