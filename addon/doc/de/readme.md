# OJS Monitor Reader — Benutzerhandbuch

**Version 1.0.0** · Autor: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Projektseite](https://github.com/mpquemel/ojs-monitor)

## 1. Beschreibung

**OJS Monitor Reader** (`ojs_monitor`) ist eine NVDA-Erweiterung, die das barrierefreie, tastaturorientierte Lesen, Überwachen und Durchsuchen wissenschaftlicher Zeitschriften auf Basis der Plattform **Open Journal Systems (OJS)** ermöglicht.

Mit einem einzigen Tastaturbefehl können Sie:

- Ein strukturiertes, screenreaderfreundliches **OJS-Dashboard** für jede konfigurierte Zeitschrift öffnen.
- Ihre **privaten Manuskripteinreichungen** (über einen OJS-3.x-API-Schlüssel) verfolgen, gruppiert nach redaktionellem Workflow-Schritt, einschließlich Redaktionsstatus, Datumsangaben, DOI, Seiten, Schlagwörtern, Themengebieten, Lizenz, PDF-/Fahnen-Links und aufklappbaren Abstracts.
- **Veröffentlichte Zeitschriftenausgaben** durchsuchen und aktuelle Artikel über OJS-REST-APIs oder RSS-/Atom-Feeds lesen.
- Eine **parallele globale Suche** über überwachte oder alle registrierten Zeitschriften mit optionalen Jahres- und Feldfiltern ausführen.
- Zeitschriften-URLs und API-Schlüssel direkt in den NVDA-Einstellungen prüfen sowie Ihre Zeitschriftenliste im JSON-Format importieren oder exportieren, ohne standardmäßig API-Schlüssel weiterzugeben.

## 2. Systemanforderungen

- **NVDA 2026.1 oder neuer** (Python 3.13, 64-Bit).
- **Windows 10 oder neuer**.
- **Aktive Internetverbindung**, um die konfigurierten OJS-Zeitschriften zu erreichen.
- Ein **OJS-3.x-API-Schlüssel** (optional — nur erforderlich zum Anzeigen privater Einreichungen).

## 3. Installation

1. Laden Sie das Paket `ojs_monitor-1.0.0.nvda-addon` herunter.
2. Öffnen Sie die Datei direkt oder gehen Sie zu **NVDA-Menü → Werkzeuge → Add-on-Store → Aus externer Quelle installieren** und wählen Sie die heruntergeladene Datei aus.
3. Bestätigen Sie die Installationsabfrage und starten Sie NVDA neu, wenn Sie dazu aufgefordert werden.

## 4. Befehle und Tastenkombinationen

| Tastenkombination | Kategorie | Aktion |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Öffnet das Dialogfeld zur Zeitschriftenauswahl und globalen Suche von OJS Monitor. |

Sie können diese Tastenbelegung jederzeit unter **NVDA-Menü → Einstellungen → Eingaben → OJS Monitor** anpassen.

## 5. Schritt-für-Schritt-Konfiguration

1. Öffnen Sie die NVDA-Einstellungen durch Drücken von **NVDA+N**, dann **E**, dann **E** (oder **NVDA+Strg+G**).
2. Wählen Sie in der Kategorieliste **OJS Monitor - Verwaltung** aus.
3. Konfigurieren Sie unter **Globale Einstellungen** die Optionen für die automatische Überwachung und das Prüfintervall (in Minuten, von 1 bis 1440).
4. Klicken Sie unter **Registrierte Zeitschriften** auf **Hinzufügen** (oder drücken Sie **Alt+H**), um Ihre erste Zeitschrift zu registrieren.
5. Füllen Sie die Felder des Dialogs aus:
   - **Zeitschriftenname**: Ein verständlicher Name für die Zeitschrift, zum Beispiel: `Brazilian Journal of Information Science`.
   - **URL**: Die Basisadresse der OJS-Zeitschrift, beginnend mit `http://` oder `https://`, zum Beispiel: `https://revistas.example.edu/index.php/bjis`.
   - **API-Schlüssel (optional)**: Fügen Sie Ihren persönlichen OJS-API-Schlüssel ein, wenn Sie Ihre eigenen Einreichungen überwachen möchten. Lassen Sie das Feld leer, wenn Sie nur öffentlich lesen möchten.
   - **Aktualisierungen überwachen**: Lassen Sie dieses Kontrollkästchen aktiviert, um die Zeitschrift bei der Suche unter „Nur überwachte Zeitschriften“ einzubeziehen.
6. Klicken Sie auf **Verbindung testen / API-Schlüssel prüfen**, um sofort zu überprüfen, ob die Zeitschrift erreichbar ist und der API-Schlüssel akzeptiert wird.
7. Drücken Sie **OK**, um die Zeitschrift hinzuzufügen, und drücken Sie dann in den NVDA-Einstellungen auf **OK**, um zu speichern.

Sie können jederzeit jede registrierte Zeitschrift in der Liste auswählen und **Bearbeiten**, **Entfernen** (fragt mit dem Namen der Zeitschrift nach einer Bestätigung) oder **Ausgewählte testen** verwenden.

## 6. So erhalten Sie einen OJS-API-Schlüssel

Ein API-Schlüssel ist **optional** zum Lesen öffentlicher Ausgaben und neuester Artikel und **erforderlich**, um den Abschnitt **Meine Einreichungen** im Privaten Dashboard anzuzeigen.

So erzeugen Sie einen API-Schlüssel in einer OJS-3.x-Zeitschrift:

1. Melden Sie sich im Webbrowser mit Ihrem Autoren-, Gutachter- oder Redakteurskonto auf der Website der Zeitschrift an.
2. Öffnen Sie Ihr Benutzerprofil (in der Regel über das Menü oben rechts → **Profil bearbeiten**).
3. Wechseln Sie zur Registerkarte **API-Schlüssel**.
4. Aktivieren Sie die Option für den API-Zugriff und klicken Sie auf **Neuen API-Schlüssel erzeugen** (oder kopieren Sie den vorhandenen Schlüssel).
5. Speichern Sie Ihr Profil auf der Website der Zeitschrift.
6. Fügen Sie den Schlüssel in das Feld **API-Schlüssel (optional)** unter **NVDA-Einstellungen → OJS Monitor - Verwaltung** ein.
7. Klicken Sie auf **Verbindung testen / API-Schlüssel prüfen**, um zu bestätigen, dass der Server eine gültige Antwort liefert (kein HTTP-Fehler 401 oder 403).

## 7. Verwendung des OJS-Dashboards

Drücken Sie **NVDA+Shift+O**, um den Dialog **OJS Monitor - Leser** zu öffnen, wählen Sie eine Zeitschrift aus und drücken Sie **Eingabe** (oder klicken Sie auf **Lesen / Durchsuchen**).

### 7.1 Lesen einer Zeitschrift mit API-Schlüssel (Privates Dashboard)

Wenn für die ausgewählte Zeitschrift ein API-Schlüssel konfiguriert ist, öffnet OJS Monitor das **Private Dashboard** direkt in einem barrierefreien, durchsuchbaren NVDA-HTML-Fenster mit dem Titel `<Zeitschriftenname> — OJS-Dashboard`.

Das Dashboard ist mit einer strengen Überschriftenhierarchie (`h1` für die Zeitschrift, `h2` für jeden Abschnitt, `h3` für jeden Eintrag) und ohne dekorative Emojis aufgebaut:

- **Kopfzeile**: Zeitschriftenname, anklickbare URL, Modusanzeige (`Privates Dashboard`), Abrufdatum und -uhrzeit im Format Ihrer NVDA-Sprache sowie die Zeitschriftenbeschreibung, sofern verfügbar.
- **Abschnitt 1 — Meine Einreichungen** (wird zuerst angezeigt):
  - Zeigt eine Zusammenfassung nach Workflow-Schritt (zum Beispiel: `3 Einreichungen: 1 in Externe Begutachtung, 2 in Produktion`).
  - Listet Einreichungen gruppiert nach Workflow-Schritt auf. Jeder Eintrag enthält die Einreichungs-`#id` und den Workflow-Link, Autoren, Workflow-Schritt und Statusbezeichnung, Einreichungsdatum, Datum der letzten Aktivität, ein aufklappbares Abstract (`Vollständiges Abstract lesen`) sowie — sofern von OJS 3.x bereitgestellt — Veröffentlichungsdatum, DOI, Seiten, Sprache, Schlagwörter, Themengebiete, veröffentlichte URL, Lizenzlink und direkte Fahnen-/PDF-Links.
- **Abschnitt 2 — Neueste Artikel der Zeitschrift** (wird nach den Einreichungen angezeigt):
  - Zeigt die Anzahl der Artikel und jede aktuelle Publikation mit anklickbarem Titel, Autoren, Veröffentlichungsdatum, Zusammenfassung und aufklappbarem vollständigem Abstract. (stammen die Daten aus der OJS-API, erscheint ein aufklappbares vollständiges Abstract; RSS/Atom-Feeds liefern meist nur die Zusammenfassung)

### 7.2 Lesen einer Zeitschrift ohne API-Schlüssel (Ausgabenbrowser & Feed-Fallback)

1. Die Erweiterung fragt die veröffentlichten Ausgaben der Zeitschrift über die OJS-REST-API ab.
2. Wenn Ausgaben vorhanden sind, öffnet sich der Dialog **Ausgabe zum Lesen auswählen**. Wählen Sie eine Ausgabe und drücken Sie **Eingabe**, um deren Artikel im Dashboard zu laden.
3. Wenn die Zeitschrift ihre Ausgabenarchiv-API einschränkt (leere Liste ohne Netzwerkfehler), meldet NVDA *„Archive eingeschränkt. Neueste Artikel werden geladen...“* und lädt automatisch die neuesten Artikel aus dem RSS-/Atom-Feed der Zeitschrift.
4. Wenn ein echter Netzwerk- oder Serverfehler auftritt (Zeitüberschreitung, DNS-Fehler, HTTP 500), meldet NVDA den genauen Fehler, anstatt eingeschränkte Archive zu behaupten.

### 7.3 Navigation im Dashboard mit dem NVDA-Lesemodus

Verwenden Sie im Dashboard-Fenster die Standardtasten des NVDA-Lesemodus:

- **H** / **Shift+H**: Zwischen Überschriften wechseln.
- **2**: Zwischen den Hauptabschnitten springen (*Meine Einreichungen*, *Neueste Artikel der Zeitschrift*).
- **3**: Von einer Einreichung oder einem Artikel zum nächsten springen.
- **K**: Zu Links springen (Artikelseiten, Workflow-Seiten, PDF-Fahnen, Lizenzen).
- **Eingabe** oder **Leertaste** auf **Vollständiges Abstract lesen**: Abstract auf- oder zuklappen.
- **Escape**: Dashboard-Fenster schließen.

## 8. Globale Suche und Filter

Mit der globalen Suche können Sie mehrere Zeitschriften parallel mit einer einzigen schlanken Netzwerkanfrage pro Zeitschrift durchsuchen.

### Schritt-für-Schritt-Beispiel

1. Drücken Sie **NVDA+Shift+O**.
2. Klicken Sie auf **Global suchen...** (oder drücken Sie **Alt+S**).
3. In **OJS-Suchmaschine**:
   - **Suchbegriff**: Geben Sie ein Stichwort oder eine Phrase ein, zum Beispiel `accessibility`.
   - **Jahresfilter (optional, z. B. 2026)**: Lassen Sie das Feld für alle Jahre leer oder geben Sie eine vierstellige Jahreszahl wie `2026` ein.
   - **Suchbereich**: Wählen Sie **Nur überwachte Zeitschriften** oder **Alle registrierten Zeitschriften**.
   - **In Feldern suchen**: Aktivieren oder deaktivieren Sie **Titel**, **Autoren**, **Zusammenfassung** und **Abstract** (standardmäßig sind alle vier aktiviert).
4. Drücken Sie **Eingabe**. NVDA meldet den Start der Suche und bleibt bis zum Abschluss ruhig; anschließend meldet NVDA die Gesamtzahl der Treffer sowie eventuelle Zeitschriftenfehler.
5. Die Ergebnisse öffnen sich in einem barrierefreien HTML-Fenster:
   - Die Kopfzeile zeigt den Suchbegriff, aktive Filter, Gesamttreffer und Abrufzeitpunkt an.
   - Jede Zeitschrift erhält einen `h2`-Abschnitt mit ihrem genauen Status: `N gefunden`, `0 gefunden` oder `Netzwerkfehler: <Grund>` — fehlgeschlagene Zeitschriften werden niemals stillschweigend ausgeblendet.
   - Passende Artikel sind chronologisch (neueste zuerst) mit `h3`-Links, Autoren, Datumsangaben, Zusammenfassungen und aufklappbaren Abstracts sortiert.

## 9. Importieren und Exportieren von Zeitschriftenlisten

Unter **NVDA-Einstellungen → OJS Monitor - Verwaltung**:

- **Liste exportieren...**: Speichert Ihre registrierten Zeitschriften in einer `.json`-Datei und meldet, wie viele Zeitschriften exportiert wurden.
  - **Sicherheitsstandard**: API-Schlüssel werden standardmäßig aus exportierten Dateien **ausgeschlossen**, sodass Sie Ihre Zeitschriftenliste sicher teilen können. Aktivieren Sie **API-Schlüssel beim Exportieren einschließen** nur, wenn Sie eine persönliche verschlüsselte oder private Sicherung erstellen.
- **Liste importieren...**: Lädt Zeitschriften aus einer `.json`-Datei, validiert URLs, überspringt Duplikate und meldet, wie viele neue Zeitschriften importiert wurden.

Beispiel für die JSON-Struktur:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Datenschutz und Netzwerknutzung

- Die Erweiterung verbindet sich ausschließlich mit den von Ihnen ausdrücklich konfigurierten OJS-Zeitschriften-URLs.
- Wenn für eine Zeitschrift ein API-Schlüssel konfiguriert ist, wird dieser ausschließlich über den HTTP-Header `Authorization: Bearer <key>` an den Server dieser Zeitschrift gesendet.
- Es finden keinerlei Telemetrie, Analysen oder Tracking durch Drittanbieter statt.
- Lokale Einstellungen werden in Ihrem NVDA-Benutzerkonfigurationsverzeichnis (`ojs_monitor_storage.json`) gespeichert. Im sicheren Modus von NVDA oder wenn Schreibzugriffe auf die Festplatte nicht erlaubt sind (`shouldWriteToDisk()` gibt `False` zurück), schreibt die Erweiterung nicht auf die Festplatte.

## 11. Einschränkungen

- **Privates Dashboard** und **Ausgabenbrowser** nutzen die OJS-3.x-REST-API (`/api/v1/submissions` und `/api/v1/issues`). Ältere OJS-2.x-Installationen oder Zeitschriften mit deaktivierter REST-API greifen für öffentliche Artikel auf RSS-/Atom-Feeds zurück.
- Die **Globale Suche** führt eine schlanke Anfrage pro Zeitschrift aus (RSS2-Feed für öffentliche Zeitschriften oder `/api/v1/submissions`, wenn ein API-Schlüssel gesetzt ist); die Suchabdeckung hängt daher von den über den jeweiligen Feed oder die API bereitgestellten Einträgen ab.
- **Automatische Hintergrundbenachrichtigungen über Aktualisierungen** sind in den globalen Einstellungen für eine zukünftige Version reserviert und senden derzeit noch keine Popup-Meldungen im Hintergrund.

## 12. Fehlerbehebung

- **Authentifizierung fehlgeschlagen (HTTP 401)**: Ihr API-Schlüssel ist ungültig oder abgelaufen. Erzeugen Sie in Ihrem OJS-Profil einen neuen API-Schlüssel und aktualisieren Sie ihn in den NVDA-Einstellungen.
- **Zugriff verweigert (HTTP 403)**: Ihr OJS-Konto oder API-Schlüssel hat keine Berechtigung für den angeforderten Endpunkt.
- **Ungültige URL. Verwenden Sie http:// oder https://**: Stellen Sie sicher, dass die Zeitschriftenadresse mit `https://` (oder `http://`) beginnt und einen gültigen Domainnamen enthält.
- **RSS-Feed nicht gefunden**: Einige Zeitschriften deaktivieren das WebFeedGatewayPlugin. Versuchen Sie, die Zeitschriften-URL direkt auf die RSS- oder Atom-Feed-URL zu setzen, wenn Sie nur öffentlich lesen möchten, oder konfigurieren Sie einen API-Schlüssel, falls Sie ein Konto haben.
- **Verbindungsfehler / Zeitüberschreitung**: Überprüfen Sie Ihre Internetverbindung oder prüfen Sie im Browser, ob der Zeitschriftenserver derzeit erreichbar ist.

## 13. Lizenz und Autor

- **Version**: 1.0.0
- **Autor**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Repository**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Lizenz**: GNU General Public License v2.0 (GPL-2.0)
