# OJS Monitor Reader — Användarhandbok

**Version 1.0.0** · Författare: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Projektsida](https://github.com/mpquemel/ojs-monitor)

## 1. Beskrivning

**OJS Monitor Reader** (`ojs_monitor`) är ett NVDA-tillägg som möjliggör tillgänglig, tangentbordsanpassad läsning, övervakning och sökning i vetenskapliga tidskrifter byggda på plattformen **Open Journal Systems (OJS)**.

Med ett enda kortkommando kan du:

- Öppna en strukturerad och skärmläsarvänlig **OJS-översikt** för valfri konfigurerad tidskrift.
- Följa dina **privata manuskriptbidrag** (via en OJS 3.x API-nyckel), grupperade efter redaktionellt arbetsflödessteg, komplett med redaktionell status, datum, DOI, sidor, nyckelord, ämnen, licens, PDF-/publiceringslänkar och expanderbara abstract.
- Bläddra i **publicerade tidskriftsnummer** och läsa senaste artiklarna från OJS REST-API:er eller RSS-/Atom-flöden.
- Köra en **parallell global sökning** över övervakade eller alla registrerade tidskrifter, med valfria års- och fältfilter.
- Validera tidskrifts-URL:er och API-nycklar direkt i NVDA:s inställningar samt importera eller exportera din tidskriftslista i JSON-format utan att läcka API-nycklar som standard.

## 2. Krav

- **NVDA 2026.1 eller senare** (Python 3.13, 64-bit).
- **Windows 10 eller senare**.
- **Aktiv internetanslutning** för att nå de konfigurerade OJS-tidskrifterna.
- En **OJS 3.x API-nyckel** (valfritt — krävs endast för att visa privata bidrag).

## 3. Installation

1. Ladda ned paketet `ojs_monitor-1.0.0.nvda-addon`.
2. Öppna filen direkt, eller gå till **NVDA-menyn → Verktyg → Tilläggsbutik → Installera från extern källa** och välj den nedladdade filen.
3. Bekräfta installationsfrågan och starta om NVDA när du blir ombedd.

## 4. Kommandon och kortkommandon

| Kortkommando | Kategori | Åtgärd |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Öppnar OJS Monitors dialogruta för val av tidskrift och global sökning. |

Du kan när som helst anpassa denna indatagest i **NVDA-menyn → Inställningar → Indatagester → OJS Monitor**.

## 5. Steg-för-steg-konfiguration

1. Öppna NVDA:s inställningar genom att trycka **NVDA+N**, sedan **I**, sedan **I** (eller **NVDA+Control+G**).
2. Välj **OJS Monitor - Hanterare** i kategorilistan.
3. Under **Globala inställningar** konfigurerar du inställningar för automatisk övervakning och kontrollintervall (i minuter, från 1 till 1440).
4. Under **Registrerade tidskrifter** klickar du på **Lägg till** (eller trycker **Alt+L**) för att registrera din första tidskrift.
5. Fyll i fälten i dialogrutan:
   - **Tidskriftens namn**: Ett lättigenkännligt namn för tidskriften, till exempel: `Brazilian Journal of Information Science`.
   - **URL**: Basadressen till OJS-tidskriften, som börjar med `http://` eller `https://`, till exempel: `https://revistas.example.edu/index.php/bjis`.
   - **API-nyckel (valfritt)**: Klistra in din personliga OJS API-nyckel om du vill övervaka dina egna bidrag. Lämna tomt om du bara vill läsa publikt innehåll.
   - **Övervaka uppdateringar**: Låt rutan vara ikryssad för att inkludera denna tidskrift vid sökning i "Endast övervakade tidskrifter".
6. Klicka på **Testa anslutning / Validera API-nyckel** för att omedelbart kontrollera att tidskriften kan nås och att API-nyckeln accepteras.
7. Tryck på **OK** för att lägga till tidskriften och tryck sedan på **OK** i NVDA:s inställningar för att spara.

Du kan när som helst markera en registrerad tidskrift i listan och använda **Redigera**, **Ta bort** (begär bekräftelse med tidskriftens namn) eller **Testa markerad**.

## 6. Hur du skaffar en OJS API-nyckel

En API-nyckel är **valfri** för att läsa publika nummer och senaste artiklar, och **krävs** för att visa avsnittet **Mina bidrag** i den Privata översikten.

Så genererar du en API-nyckel i en OJS 3.x-tidskrift:

1. Logga in på tidskriftens webbplats i webbläsaren med ditt författar-, granskar- eller redaktörskonto.
2. Öppna din användarprofil (vanligtvis i menyn uppe till höger → **Redigera profil**).
3. Gå till fliken **API-nyckel**.
4. Markera alternativet för att aktivera API-åtkomst och klicka på **Generera ny API-nyckel** (eller kopiera befintlig nyckel).
5. Spara din profil på tidskriftens webbplats.
6. Klistra in nyckeln i fältet **API-nyckel (valfritt)** under **NVDA-inställningar → OJS Monitor - Hanterare**.
7. Klicka på **Testa anslutning / Validera API-nyckel** för att bekräfta att servern returnerar ett giltigt svar (inget HTTP 401- eller 403-fel).

## 7. Använda OJS-översikten

Tryck **NVDA+Shift+O** för att öppna dialogrutan **OJS Monitor - Läsare**, välj en tidskrift och tryck **Enter** (eller klicka på **Läs / Bläddra**).

### 7.1 Läsa en tidskrift med API-nyckel (Privat översikt)

När den valda tidskriften har en konfigurerad API-nyckel öppnar OJS Monitor den **Privata översikten** direkt i ett tillgängligt, bläddringsbart NVDA HTML-fönster med titeln `<Tidskriftens namn> — OJS-översikt`.

Översikten är uppbyggd med strikt rubrikhierarki (`h1` för tidskriften, `h2` för varje avsnitt, `h3` för varje post) och utan dekorativa emojis:

- **Sidhuvud**: Tidskriftens namn, klickbar URL, lägesindikator (`Privat översikt`), hämtningsdatum och tid formaterade på ditt NVDA-språk samt tidskriftsbeskrivning när den finns tillgänglig.
- **Avsnitt 1 — Mina bidrag** (visas först):
  - Visar en sammanfattning per arbetsflödessteg (till exempel: `3 bidrag: 1 i Extern granskning, 2 i Produktion`).
  - Listar bidrag grupperade efter arbetsflödessteg. Varje post innehåller bidragets `#id` och länk till arbetsflödet, författare, arbetsflödessteg och statusetikett, inskickningsdatum, datum för senaste aktivitet, expanderbart abstract (`Läs hela abstract`) samt — när det tillhandahålls av OJS 3.x — publiceringsdatum, DOI, sidor, språk, nyckelord, ämnen, publicerad URL, licenslänk och direkta länkar till publiceringsfiler/PDF.
- **Avsnitt 2 — Senaste artiklarna från tidskriften** (visas efter bidragen):
  - Visar antalet artiklar och varje ny publikation med klickbar titel, författare, publiceringsdatum, sammanfattning och expanderbart fullständigt abstract. (när data kommer från OJS-API:et visas ett expanderbart fullständigt abstract; RSS/Atom-flöden ger oftast bara sammanfattningen)

### 7.2 Läsa en tidskrift utan API-nyckel (Nummerbläddrare och flödesreserv)

1. Tillägget frågar efter tidskriftens publicerade nummer via OJS REST-API.
2. Om nummer returneras öppnas dialogrutan **Välj nummer att läsa**. Välj ett nummer och tryck **Enter** för att läsa in dess artiklar i översikten.
3. Om tidskriften begränsar sitt nummerarkiv-API (och returnerar en tom lista utan nätverksfel) meddelar NVDA *"Arkiven är begränsade. Läser in senaste artiklarna..."* och läser automatiskt in de senaste artiklarna från tidskriftens RSS-/Atom-flöde.
4. Om ett verkligt nätverks- eller serverfel inträffar (timeout, DNS-fel, HTTP 500) meddelar NVDA det exakta felet i stället för att påstå att arkiven är begränsade.

### 7.3 Navigera i översikten med NVDA:s bläddringsläge

I översiktsfönstret använder du NVDA:s vanliga tangenter för bläddringsläge:

- **H** / **Shift+H**: Flytta mellan rubriker.
- **2**: Hoppa mellan huvudavsnitt (*Mina bidrag*, *Senaste artiklarna från tidskriften*).
- **3**: Hoppa från ett bidrag eller en artikel till nästa.
- **K**: Hoppa till länkar (artikelsidor, arbetsflödessidor, PDF-filer, licenser).
- **Enter** eller **Mellanslag** på **Läs hela abstract**: Expandera eller fäll ihop abstract.
- **Escape**: Stäng översiktsfönstret.

## 8. Global sökning och filter

Med global sökning kan du söka i flera tidskrifter parallellt med en enda lättviktig nätverksförfrågan per tidskrift.

### Steg-för-steg-exempel

1. Tryck **NVDA+Shift+O**.
2. Klicka på **Sök globalt...** (eller tryck **Alt+S**).
3. I **OJS-sökmotor**:
   - **Sökterm**: Skriv ett nyckelord eller en fras, till exempel `accessibility`.
   - **Årsfilter (valfritt, t.ex. 2026)**: Lämna tomt för alla år, eller ange ett fyrsiffrigt årtal som `2026`.
   - **Sökomfång**: Välj **Endast övervakade tidskrifter** eller **Alla registrerade tidskrifter**.
   - **Sök i fält**: Markera eller avmarkera **Titel**, **Författare**, **Sammanfattning** och **Abstract** (alla fyra är markerade som standard).
4. Tryck **Enter**. NVDA meddelar att sökningen har startat och förblir tyst tills sökningen är klar, och meddelar därefter det totala antalet träffar samt eventuella tidskriftsfel.
5. Resultaten öppnas i ett tillgängligt HTML-fönster:
   - Sidhuvudet visar söktermen, aktiva filter, totalt antal träffar och hämtningstidpunkt.
   - Varje tidskrift får ett `h2`-avsnitt som rapporterar sin exakta status: `N träffar`, `0 träffar` eller `nätverksfel: <orsak>` — misslyckade tidskrifter döljs aldrig tyst.
   - Matchande artiklar sorteras kronologiskt (nyaste först) med `h3`-länkar, författare, datum, sammanfattningar och expanderbara abstract.

## 9. Importera och exportera tidskriftslistor

Under **NVDA-inställningar → OJS Monitor - Hanterare**:

- **Exportera lista...**: Sparar dina registrerade tidskrifter till en `.json`-fil och rapporterar hur många tidskrifter som exporterades.
  - **Säkerhetsstandard**: API-nycklar **utesluts** som standard från exporterade filer så att du tryggt kan dela din tidskriftslista. Markera **Inkludera API-nycklar vid export** endast när du skapar en personlig krypterad eller privat säkerhetskopia.
- **Importera lista...**: Läser in tidskrifter från en `.json`-fil, validerar URL:er, hoppar över dubbletter och rapporterar hur många nya tidskrifter som importerades.

Exempel på JSON-struktur:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Integritet och nätverksanvändning

- Tillägget ansluter endast till de OJS-tidskrifts-URL:er som du uttryckligen konfigurerar.
- När en API-nyckel är konfigurerad för en tidskrift skickas den uteslutande till den tidskriftens server via HTTP-huvudet `Authorization: Bearer <key>`.
- Ingen telemetri, analys eller spårning från tredje part utförs.
- Lokala inställningar lagras i din NVDA-användarkonfigurationsmapp (`ojs_monitor_storage.json`). I NVDA:s säkra läge eller när skrivning till disk inte tillåts (`shouldWriteToDisk()` returnerar `False`) avstår tillägget från att skriva till disk.

## 11. Begränsningar

- **Privat översikt** och **Nummerbläddrare** bygger på OJS 3.x REST-API (`/api/v1/submissions` och `/api/v1/issues`). Äldre OJS 2.x-installationer eller tidskrifter med inaktiverat REST-API faller tillbaka på RSS-/Atom-flöden för publika artiklar.
- **Global sökning** utför en lättviktig förfrågan per tidskrift (RSS2-flöde för publika tidskrifter eller `/api/v1/submissions` när en API-nyckel anges), så söktäckningen beror på vilka poster som exponeras av varje tidskrifts flöde eller API.
- **Automatiska bakgrundsaviseringar om uppdateringar** är reserverade i de globala inställningarna för en framtida version och skickar ännu inga popup-aviseringar i bakgrunden.

## 12. Felsökning

- **Autentisering misslyckades (HTTP 401)**: Din API-nyckel är ogiltig eller har löpt ut. Generera en ny API-nyckel i din OJS-profil och uppdatera den i NVDA:s inställningar.
- **Åtkomst nekad (HTTP 403)**: Ditt OJS-konto eller din API-nyckel saknar behörighet för den begärda slutpunkten.
- **Ogiltig URL. Använd http:// eller https://**: Kontrollera att tidskriftens adress börjar med `https://` (eller `http://`) och innehåller ett giltigt domännamn.
- **RSS-flöde hittades inte**: Vissa tidskrifter inaktiverar tillägget WebFeedGatewayPlugin. Prova att peka tidskriftens URL direkt mot dess RSS- eller Atom-flödes-URL om du bara behöver publik läsning, eller konfigurera en API-nyckel om du har ett konto.
- **Anslutningsfel / Timeout**: Kontrollera din internetanslutning eller verifiera i en webbläsare att tidskriftens server för närvarande är online.

## 13. Licens och författare

- **Version**: 1.0.0
- **Författare**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Arkiv**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Licens**: GNU General Public License v2.0 (GPL-2.0)
