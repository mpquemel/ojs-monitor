# OJS Monitor Reader — Gebruikershandleiding

**Versie 1.0.0** · Auteur: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Projectpagina](https://github.com/mpquemel/ojs-monitor)

## 1. Beschrijving

**OJS Monitor Reader** (`ojs_monitor`) is een NVDA-add-on die toegankelijk, toetsenbordgericht lezen, volgen en doorzoeken van wetenschappelijke tijdschriften op het **Open Journal Systems (OJS)**-platform mogelijk maakt.

Met één sneltoets kunt u:

- Een gestructureerd, schermlezervriendelijk **OJS-dashboard** openen voor elk geconfigureerd tijdschrift.
- Uw **eigen manuscriptinzendingen** volgen (via een OJS 3.x API-sleutel), gegroepeerd op redactionele workflowfase, compleet met redactionele status, datums, DOI, pagina's, trefwoorden, onderwerpen, licentie, PDF-/proeflinks en uitklapbare abstracts.
- **Gepubliceerde tijdschriftnummers** doorbladeren en recente artikelen lezen via OJS REST API's of RSS-/Atom-feeds.
- Een **parallelle globale zoekopdracht** uitvoeren over gecontroleerde of alle geregistreerde tijdschriften, met optionele jaar- en veldfilters.
- Tijdschrift-URL's en API-sleutels rechtstreeks vanuit de NVDA-instellingen valideren, en uw tijdschriftenlijst in JSON-indeling importeren of exporteren zonder standaard API-sleutels prijs te geven.

## 2. Vereisten

- **NVDA 2026.1 of hoger** (Python 3.13, 64-bit).
- **Windows 10 of hoger**.
- **Actieve internetverbinding** om de geconfigureerde OJS-tijdschriften te bereiken.
- Een **OJS 3.x API-sleutel** (optioneel — alleen vereist om eigen inzendingen te bekijken).

## 3. Installatie

1. Download het pakket `ojs_monitor-1.0.0.nvda-addon`.
2. Open het bestand direct, of ga naar **NVDA-menu → Extra → Add-on Store → Installeren vanuit externe bron** en selecteer het gedownloade bestand.
3. Bevestig de installatievraag en herstart NVDA wanneer daarom wordt gevraagd.

## 4. Opdrachten en sneltoetsen

| Sneltoets | Categorie | Actie |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Opent het dialoogvenster voor tijdschriftselectie en globaal zoeken van OJS Monitor. |

U kunt dit invoergebaar op elk moment aanpassen via **NVDA-menu → Opties → Invoerhandelingen → OJS Monitor**.

## 5. Stapsgewijze configuratie

1. Open de NVDA-instellingen door op **NVDA+N**, daarna **O**, daarna **I** (of **NVDA+Control+G**) te drukken.
2. Selecteer in de categorielijst **OJS Monitor - Beheer**.
3. Configureer onder **Globale instellingen** de voorkeuren voor automatische controle en het controle-interval (in minuten, van 1 tot 1440).
4. Klik onder **Geregistreerde tijdschriften** op **Toevoegen** (of druk op **Alt+T**) om uw eerste tijdschrift te registreren.
5. Vul de velden van het dialoogvenster in:
   - **Naam van het tijdschrift**: Een herkenbare naam voor het tijdschrift, bijvoorbeeld: `Brazilian Journal of Information Science`.
   - **URL**: Het basisadres van het OJS-tijdschrift, beginnend met `http://` of `https://`, bijvoorbeeld: `https://revistas.example.edu/index.php/bjis`.
   - **API-sleutel (optioneel)**: Plak uw persoonlijke OJS API-sleutel als u uw eigen inzendingen wilt volgen. Laat leeg voor alleen openbaar lezen.
   - **Updates controleren**: Houd dit aangevinkt om dit tijdschrift mee te nemen bij zoeken in "Alleen gecontroleerde tijdschriften".
6. Klik op **Verbinding testen / API-sleutel valideren** om direct te controleren of het tijdschrift bereikbaar is en de API-sleutel wordt geaccepteerd.
7. Druk op **OK** om het tijdschrift toe te voegen en druk daarna op **OK** in de NVDA-instellingen om op te slaan.

U kunt elk geregistreerd tijdschrift in de lijst selecteren en op elk moment **Bewerken**, **Verwijderen** (vraagt bevestiging met de naam van het tijdschrift) of **Geselecteerde testen** gebruiken.

## 6. Een OJS API-sleutel verkrijgen

Een API-sleutel is **optioneel** voor het lezen van openbare nummers en nieuwste artikelen, en **vereist** om de sectie **Mijn inzendingen** in het Privédashboard weer te geven.

Een API-sleutel genereren in een OJS 3.x-tijdschrift:

1. Meld u in uw webbrowser aan op de website van het tijdschrift met uw auteurs-, beoordelaars- of redacteursaccount.
2. Open uw gebruikersprofiel (meestal via het menu rechtsboven → **Profiel bewerken**).
3. Ga naar het tabblad **API-sleutel**.
4. Vink de optie aan om API-toegang in te schakelen en klik op **Nieuwe API-sleutel genereren** (of kopieer de bestaande sleutel).
5. Sla uw profiel op de website van het tijdschrift op.
6. Plak de sleutel in het veld **API-sleutel (optioneel)** in **NVDA-instellingen → OJS Monitor - Beheer**.
7. Klik op **Verbinding testen / API-sleutel valideren** om te bevestigen dat de server een geldig antwoord teruggeeft (geen HTTP 401- of 403-fout).

## 7. Het OJS-dashboard gebruiken

Druk op **NVDA+Shift+O** om het dialoogvenster **OJS Monitor - Lezer** te openen, kies een tijdschrift en druk op **Enter** (of klik op **Lezen / Bladeren**).

### 7.1 Een tijdschrift lezen met API-sleutel (Privédashboard)

Wanneer voor het geselecteerde tijdschrift een API-sleutel is geconfigureerd, opent OJS Monitor direct het **Privédashboard** in een toegankelijk, doorzoekbaar NVDA HTML-venster met de titel `<Naam van het tijdschrift> — OJS-dashboard`.

Het dashboard is opgebouwd met een strikte koppenhiërarchie (`h1` voor het tijdschrift, `h2` voor elke sectie, `h3` voor elk item) en zonder decoratieve emoji's:

- **Koptekst**: Naam van het tijdschrift, klikbare URL, modusindicator (`Privédashboard`), raadplegingsdatum en -tijd opgemaakt in uw NVDA-taal, en beschrijving van het tijdschrift indien beschikbaar.
- **Sectie 1 — Mijn inzendingen** (wordt als eerste getoond):
  - Toont een samenvatting per fase (bijvoorbeeld: `3 inzendingen: 1 in Externe beoordeling, 2 in Productie`).
  - Somt inzendingen gegroepeerd op workflowfase op. Elke vermelding bevat het inzendings-`#id` en de workflowlink, auteurs, workflowfase en statuslabel, indieningsdatum, datum van laatste activiteit, uitklapbare abstract (`Volledige abstract lezen`), en — wanneer aangeleverd door OJS 3.x — publicatiedatum, DOI, pagina's, taal, trefwoorden, onderwerpen, gepubliceerde URL, licentielink en directe proef-/PDF-links.
- **Sectie 2 — Nieuwste artikelen uit het tijdschrift** (wordt na de inzendingen getoond):
  - Toont het aantal artikelen en elke recente publicatie met klikbare titel, auteurs, publicatiedatum, samenvatting en uitklapbare volledige abstract. (komen de gegevens uit de OJS-API, dan verschijnt een uitklapbare volledige abstract; RSS/Atom-feeds bieden meestal alleen de samenvatting)

### 7.2 Een tijdschrift lezen zonder API-sleutel (Nummerbrowser & feed-terugval)

1. De add-on vraagt de gepubliceerde nummers van het tijdschrift op via de OJS REST API.
2. Als er nummers worden vermeld, opent het dialoogvenster **Selecteer nummer om te lezen**. Kies een nummer en druk op **Enter** om de artikelen in het dashboard te laden.
3. Als het tijdschrift de archief-API voor nummers beperkt (en zonder netwerkfout een lege lijst retourneert), kondigt NVDA *"Archieven zijn beperkt. Nieuwste artikelen worden geladen..."* aan en laadt automatisch de nieuwste artikelen uit de RSS-/Atom-feed van het tijdschrift.
4. Als er een echte netwerk- of serverfout optreedt (time-out, DNS-fout, HTTP 500), meldt NVDA de exacte fout in plaats van te beweren dat de archieven beperkt zijn.

### 7.3 Navigeren in het dashboard met NVDA-bladermodus

Gebruik in het dashboardvenster de standaardtoetsen van de NVDA-bladermodus:

- **H** / **Shift+H**: Verplaatsen tussen koppen.
- **2**: Springen tussen hoofdsecties (*Mijn inzendingen*, *Nieuwste artikelen uit het tijdschrift*).
- **3**: Springen van de ene inzending of het ene artikel naar de volgende.
- **K**: Springen naar links (artikelpagina's, workflowpagina's, PDF-proeven, licenties).
- **Enter** of **Spatie** op **Volledige abstract lezen**: De abstract uitklappen of samenvouwen.
- **Escape**: Het dashboardvenster sluiten.

## 8. Globaal zoeken en filters

Met globaal zoeken kunt u meerdere tijdschriften parallel doorzoeken met één lichte netwerkaanvraag per tijdschrift.

### Stapsgewijs voorbeeld

1. Druk op **NVDA+Shift+O**.
2. Klik op **Globaal zoeken...** (of druk op **Alt+Z**).
3. In **OJS-zoekmachine**:
   - **Zoekterm**: Typ een trefwoord of zin, bijvoorbeeld `accessibility`.
   - **Jaarfilter (optioneel, bijv. 2026)**: Laat leeg voor alle jaren, of voer een jaartal van vier cijfers in zoals `2026`.
   - **Zoekbereik**: Kies **Alleen gecontroleerde tijdschriften** of **Alle geregistreerde tijdschriften**.
   - **Zoeken in velden**: Vink **Titel**, **Auteurs**, **Samenvatting** en **Abstract** aan of uit (alle vier staan standaard aangevinkt).
4. Druk op **Enter**. NVDA kondigt het begin van de zoekopdracht aan en blijft stil totdat het zoeken is voltooid, waarna het totaal aantal resultaten en eventuele tijdschriftfouten worden gemeld.
5. De resultaten worden geopend in een toegankelijk HTML-venster:
   - De koptekst toont de gezochte term, actieve filters, totaal aantal resultaten en het tijdstip van raadpleging.
   - Elk tijdschrift krijgt een `h2`-sectie met de exacte status: `N gevonden`, `0 gevonden` of `netwerkfout: <reden>` — tijdschriften met fouten worden nooit stilzwijgend verborgen.
   - Overeenkomende artikelen worden chronologisch gesorteerd (nieuwste eerst) met `h3`-links, auteurs, datums, samenvattingen en uitklapbare abstracts.

## 9. Tijdschriftenlijsten importeren en exporteren

In **NVDA-instellingen → OJS Monitor - Beheer**:

- **Lijst exporteren...**: Slaat uw geregistreerde tijdschriften op in een `.json`-bestand en meldt hoeveel tijdschriften zijn geëxporteerd.
  - **Standaardbeveiliging**: API-sleutels worden standaard **uitgesloten** van geëxporteerde bestanden, zodat u uw tijdschriftenlijst veilig kunt delen. Vink **API-sleutels opnemen bij exporteren** alleen aan bij het maken van een persoonlijke versleutelde of privéback-up.
- **Lijst importeren...**: Laadt tijdschriften uit een `.json`-bestand, valideert URL's, slaat duplicaten over en meldt hoeveel nieuwe tijdschriften zijn geïmporteerd.

Voorbeeld van JSON-structuur:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Privacy en netwerkgebruik

- De add-on maakt uitsluitend verbinding met de OJS-tijdschrift-URL's die u expliciet configureert.
- Wanneer een API-sleutel is geconfigureerd voor een tijdschrift, wordt deze uitsluitend verzonden naar de server van dat tijdschrift via de HTTP-header `Authorization: Bearer <key>`.
- Er vindt geen telemetrie, analyse of tracking door derden plaats.
- Lokale instellingen worden opgeslagen in uw NVDA-gebruikersconfiguratiemap (`ojs_monitor_storage.json`). In de beveiligde modus van NVDA of wanneer schrijven naar schijf niet is toegestaan (`shouldWriteToDisk()` geeft `False` terug), schrijft de add-on niet naar schijf.

## 11. Beperkingen

- **Privédashboard** en **Nummerbrowser** vertrouwen op de OJS 3.x REST API (`/api/v1/submissions` en `/api/v1/issues`). Oudere OJS 2.x-installaties of tijdschriften met uitgeschakelde REST API vallen voor openbare artikelen terug op RSS-/Atom-feeds.
- **Globaal zoeken** voert één lichte aanvraag per tijdschrift uit (RSS2-feed voor openbare tijdschriften, of `/api/v1/submissions` wanneer een API-sleutel is ingesteld), dus de zoekdekking hangt af van de items die door de feed of API van elk tijdschrift worden aangeboden.
- **Automatische achtergrondmeldingen bij updates** zijn in de globale instellingen gereserveerd voor een toekomstige versie en tonen nog geen pop-upmeldingen op de achtergrond.

## 12. Probleemoplossing

- **Authenticatie mislukt (HTTP 401)**: Uw API-sleutel is ongeldig of verlopen. Genereer een nieuwe API-sleutel in uw OJS-profiel en werk deze bij in de NVDA-instellingen.
- **Toegang geweigerd (HTTP 403)**: Uw OJS-account of API-sleutel heeft geen machtiging om het opgevraagde eindpunt te benaderen.
- **Ongeldige URL. Gebruik http:// of https://**: Zorg ervoor dat het adres van het tijdschrift begint met `https://` (of `http://`) en een geldige domeinnaam bevat.
- **RSS-feed niet gevonden**: Sommige tijdschriften schakelen de WebFeedGatewayPlugin uit. Probeer de tijdschrift-URL rechtstreeks te laten verwijzen naar de RSS- of Atom-feed-URL als u alleen openbaar wilt lezen, of configureer een API-sleutel als u een account heeft.
- **Verbindingsfout / Time-out**: Controleer uw internetverbinding of controleer in een browser of de server van het tijdschrift momenteel online is.

## 13. Licentie en auteur

- **Versie**: 1.0.0
- **Auteur**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Repository**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Licentie**: GNU General Public License v2.0 (GPL-2.0)
