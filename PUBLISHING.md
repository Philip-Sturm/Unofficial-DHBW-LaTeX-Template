# Veröffentlichung – Maintainer-Checkliste

Dieses Repository ist die separate, aus der bereinigten Vorlage erzeugte Veröffentlichungskopie. Das alte private Entwicklungsrepository mit historischen Logos bleibt privat.

## Rechte und Herkunft

- [x] Schriftliche Genehmigung zur Weiterverbreitung unter Apache 2.0 erhalten (11.12.2026).
- [x] Originale LICENSE aus Upstream v2.0.0 übernommen.
- [x] Originale NOTICE mit zusätzlichem Bearbeiterhinweis übernommen.
- [ ] Bearbeitete LaTeX-Quelldateien kennzeichnen und prüfen.
- [x] Inoffiziellen Charakter und lokale Logo-Nutzung dokumentiert.

## Vor Veröffentlichung prüfen

- [ ] Neutralen Build aus frischem Checkout und die Beispiel-PDF prüfen.
- [ ] Git-Historie, Branches, Tags, Releases und Dateiinhalte abschließend auf personenbezogene Daten, vertrauliche Inhalte und Logos prüfen.
- [ ] Repository als Template markieren und Beschreibung kontrollieren.
- [ ] Nach gemeinsamer Freigabe: Settings → General → Danger Zone → Change repository visibility → Public.
- [ ] Release `v1.0.0` erstellen. Neutrale Beispiel-PDF als Release-Anhang beifügen (optional).
- [ ] Download, Lizenzanzeige und Template-Funktion ohne Anmeldung prüfen.
- [ ] Prof. Pfisterer den Link und den geplanten Beitrag zur Upstream-Vorlage senden.

## Vorschau erzeugen

Aus einem Git-Checkout mit installierten LaTeX-Paketen:

```bash
python scripts/build-preview.py
```

Das Skript verwendet ausschließlich versionierte HEAD-Dateien, keine lokalen Metadaten oder Logos, und speichert das Ergebnis standardmäßig neben dem Repository. Vor Veröffentlichung das Ergebnis visuell prüfen.
