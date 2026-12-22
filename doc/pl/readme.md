# OJS Monitor Reader — Podręcznik użytkownika

**Wersja 1.0.0** · Autor: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Strona projektu](https://github.com/mpquemel/ojs-monitor)

## 1. Opis

**OJS Monitor Reader** (`ojs_monitor`) to dodatek dla NVDA umożliwiający dostępne, zorientowane na obsługę klawiaturą czytanie, monitorowanie i przeszukiwanie czasopism naukowych działających na platformie **Open Journal Systems (OJS)**.

Za pomocą jednego skrótu klawiszowego możesz:

- Otworzyć uporządkowany, przyjazny dla czytników ekranu **Panel OJS** dla dowolnego skonfigurowanego czasopisma.
- Śledzić swoje **prywatne zgłoszenia manuskryptów** (za pomocą klucza API OJS 3.x), pogrupowane według etapu procesu redakcyjnego, wraz ze statusem redakcyjnym, datami, identyfikatorem DOI, numerami stron, słowami kluczowymi, tematami, licencją, linkami do plików PDF/szczotek oraz rozwijanymi abstraktami.
- Przeglądać **opublikowane numery czasopism** i czytać najnowsze artykuły z interfejsów OJS REST API lub kanałów RSS/Atom.
- Uruchamiać **równoległe wyszukiwanie globalne** w monitorowanych lub wszystkich zarejestrowanych czasopismach, z opcjonalnymi filtrami roku i pól.
- Weryfikować adresy URL czasopism i klucze API bezpośrednio w ustawieniach NVDA oraz importować i eksportować listę czasopism w formacie JSON bez domyślnego ujawniania kluczy API.

## 2. Wymagania

- **NVDA 2026.1 lub nowsza** (Python 3.13, 64-bit).
- **Windows 10 lub nowszy**.
- **Aktywne połączenie z Internetem** umożliwiające dostęp do skonfigurowanych czasopism OJS.
- **Klucz API OJS 3.x** (opcjonalny — wymagany wyłącznie do przeglądania prywatnych zgłoszeń).

## 3. Instalacja

1. Pobierz pakiet `ojs_monitor-1.0.0.nvda-addon`.
2. Otwórz plik bezpośrednio lub przejdź do **Menu NVDA → Narzędzia → Sklep z dodatkami → Zainstaluj ze źródła zewnętrznego** i wskaż pobrany plik.
3. Potwierdź monit instalacji i uruchom ponownie NVDA, gdy zostaniesz o to poproszony.

## 4. Polecenia i skróty klawiszowe

| Skrót | Kategoria | Działanie |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Otwiera okno wyboru czasopisma OJS Monitor oraz wyszukiwania globalnego. |

Możesz dostosować ten gest w dowolnym momencie w **Menu NVDA → Ustawienia → Zdarzenia wejścia → OJS Monitor**.

## 5. Konfiguracja krok po kroku

1. Otwórz Ustawienia NVDA, naciskając **NVDA+N**, następnie **U**, potem **U** (lub **NVDA+Control+G**).
2. Na liście kategorii wybierz **OJS Monitor — Menedżer**.
3. W sekcji **Ustawienia globalne** skonfiguruj preferencje automatycznego monitorowania oraz interwał sprawdzania (w minutach, od 1 do 1440).
4. W sekcji **Zarejestrowane czasopisma** kliknij **Dodaj** (lub naciśnij **Alt+D**), aby zarejestrować pierwsze czasopismo.
5. Wypełnij pola okna dialogowego:
   - **Nazwa czasopisma**: Przyjazna nazwa czasopisma, na przykład: `Brazilian Journal of Information Science`.
   - **Adres URL**: Podstawowy adres czasopisma OJS zaczynający się od `http://` lub `https://`, na przykład: `https://revistas.example.edu/index.php/bjis`.
   - **Klucz API (opcjonalny)**: Wklej swój osobisty klucz API OJS, jeśli chcesz monitorować własne zgłoszenia. Pozostaw puste, jeśli interesuje Cię tylko publiczne czytanie.
   - **Monitoruj aktualizacje**: Pozostaw zaznaczone, aby uwzględniać to czasopismo przy wyszukiwaniu „Tylko monitorowane czasopisma”.
6. Kliknij **Testuj połączenie / Zweryfikuj klucz API**, aby natychmiast sprawdzić, czy czasopismo jest osiągalne i czy klucz API został zaakceptowany.
7. Naciśnij **OK**, aby dodać czasopismo, a następnie naciśnij **OK** w Ustawieniach NVDA, aby zapisać zmiany.

W dowolnym momencie możesz zaznaczyć dowolne zarejestrowane czasopismo na liście i użyć przycisków **Edytuj**, **Usuń** (wyświetla prośbę o potwierdzenie z nazwą czasopisma) lub **Testuj wybrane**.

## 6. Jak uzyskać klucz API OJS

Klucz API jest **opcjonalny** do czytania publicznych numerów i najnowszych artykułów oraz **wymagany** do wyświetlania sekcji **Moje zgłoszenia** w Panelu prywatnym.

Aby wygenerować klucz API w czasopiśmie OJS 3.x:

1. Zaloguj się na stronie czasopisma w przeglądarce internetowej na swoje konto autora, recenzenta lub redaktora.
2. Otwórz swój profil użytkownika (zwykle w prawym górnym menu → **Edytuj profil**).
3. Przejdź do zakładki **Klucz API**.
4. Zaznacz opcję włączającą dostęp do API i kliknij **Wygeneruj nowy klucz API** (lub skopiuj istniejący klucz).
5. Zapisz profil na stronie czasopisma.
6. Wklej klucz w polu **Klucz API (opcjonalny)** w **Ustawienia NVDA → OJS Monitor — Menedżer**.
7. Kliknij **Testuj połączenie / Zweryfikuj klucz API**, aby potwierdzić, że serwer zwraca prawidłową odpowiedź (bez błędów HTTP 401 ani 403).

## 7. Korzystanie z Panelu OJS

Naciśnij **NVDA+Shift+O**, aby otworzyć okno **OJS Monitor — Czytnik**, wybierz czasopismo i naciśnij **Enter** (lub kliknij **Czytaj / Przeglądaj**).

### 7.1 Czytanie czasopisma z kluczem API (Panel prywatny)

Gdy wybrane czasopismo ma skonfigurowany klucz API, OJS Monitor otwiera **Panel prywatny** bezpośrednio w dostępnym oknie HTML NVDA z trybem przeglądania, zatytułowanym `<Nazwa czasopisma> — Panel OJS`.

Panel zachowuje ścisłą hierarchię nagłówków (`h1` dla czasopisma, `h2` dla każdej sekcji, `h3` dla każdego elementu) i nie zawiera dekoracyjnych emoji:

- **Nagłówek**: Nazwa czasopisma, klikalny adres URL, wskaźnik trybu (`Panel prywatny`), data i godzina sprawdzenia sformatowane zgodnie z językiem NVDA oraz opis czasopisma, jeśli jest dostępny.
- **Sekcja 1 — Moje zgłoszenia** (wyświetlana jako pierwsza):
  - Wyświetla podsumowanie liczby zgłoszeń według etapów (na przykład: `Zgłoszenia (3): 1 w: Recenzja zewnętrzna, 2 w: Produkcja`).
  - Prezentuje listę zgłoszeń pogrupowanych według etapu procesu redakcyjnego. Każdy wpis zawiera numer zgłoszenia `#id` i link do przepływu pracy, autorów, etap procesu i etykietę statusu, datę zgłoszenia, datę ostatniej aktywności, rozwijany abstrakt (`Czytaj pełny abstrakt`) oraz — gdy są dostarczane przez OJS 3.x — datę publikacji, DOI, strony, język, słowa kluczowe, tematy, adres publikacji, link do licencji oraz bezpośrednie linki do plików PDF/szczotek.
- **Sekcja 2 — Najnowsze artykuły z czasopisma** (wyświetlana po zgłoszeniach):
  - Wyświetla liczbę artykułów oraz każdą najnowszą publikację z klikalnym tytułem, autorami, datą publikacji, podsumowaniem i rozwijanym pełnym abstraktem.

### 7.2 Czytanie czasopisma bez klucza API (Przeglądarka numerów i rezerwowy kanał RSS/Atom)

1. Dodatek pobiera listę opublikowanych numerów czasopisma przez OJS REST API.
2. Jeśli numery są dostępne, otwiera się okno **Wybierz numer do czytania**. Wybierz numer i naciśnij **Enter**, aby załadować jego artykuły w panelu.
3. Jeśli czasopismo ogranicza dostęp do API archiwum numerów (zwracając pustą listę bez błędu sieci), NVDA ogłasza *„Dostęp do archiwum jest ograniczony. Ładowanie najnowszych artykułów...”* i automatycznie ładuje najnowsze artykuły z kanału RSS/Atom czasopisma.
4. Jeśli wystąpi rzeczywisty błąd sieci lub serwera (przekroczenie czasu oczekiwania, błąd DNS, HTTP 500), NVDA ogłasza dokładny komunikat błędu zamiast informować o ograniczeniu archiwum.

### 7.3 Nawigacja w panelu w trybie przeglądania NVDA

Wewnątrz okna panelu używaj standardowych klawiszy trybu przeglądania NVDA:

- **H** / **Shift+H**: Przechodzenie między nagłówkami.
- **2**: Przeskakiwanie między głównymi sekcjami (*Moje zgłoszenia*, *Najnowsze artykuły z czasopisma*).
- **3**: Przechodzenie od jednego zgłoszenia lub artykułu do następnego.
- **K**: Przeskakiwanie do linków (strony artykułów, strony przepływu pracy, pliki PDF, licencje).
- **Enter** lub **Spacja** na elemencie **Czytaj pełny abstrakt**: Rozwijanie lub zwijanie abstraktu.
- **Escape**: Zamknięcie okna panelu.

## 8. Wyszukiwanie globalne i filtry

Wyszukiwanie globalne pozwala odpytywać wiele czasopism równolegle przy użyciu jednego lekkiego zapytania sieciowego na czasopismo.

### Przykład krok po kroku

1. Naciśnij **NVDA+Shift+O**.
2. Kliknij **Wyszukiwanie globalne...** (lub naciśnij **Alt+W**).
3. W oknie **Wyszukiwarka OJS**:
   - **Szukane wyrażenie**: Wpisz słowo kluczowe lub frazę, na przykład `accessibility`.
   - **Filtr roku (opcjonalnie, np. 2026)**: Pozostaw puste, aby uwzględnić wszystkie lata, lub wpisz czterocyfrowy rok, np. `2026`.
   - **Zakres wyszukiwania**: Wybierz **Tylko monitorowane czasopisma** lub **Wszystkie zarejestrowane czasopisma**.
   - **Szukaj w polach**: Zaznacz lub odznacz pola **Tytuł**, **Autorzy**, **Podsumowanie** i **Abstrakt** (domyślnie zaznaczone są wszystkie cztery).
4. Naciśnij **Enter**. NVDA ogłosi rozpoczęcie wyszukiwania i pozostanie cicho do czasu jego zakończenia, po czym ogłosi łączną liczbę dopasowań oraz ewentualne błędy czasopism.
5. Wyniki otworzą się w dostępnym oknie HTML:
   - Nagłówek zawiera wyszukiwane wyrażenie, aktywne filtry, łączną liczbę dopasowań oraz czas sprawdzenia.
   - Każde czasopismo otrzymuje sekcję `h2` z dokładnym statusem: `Znaleziono N`, `Znaleziono 0` lub `błąd sieci: <powód>` — czasopisma, dla których wystąpił błąd, nigdy nie są po cichu ukrywane.
   - Pasujące artykuły są sortowane chronologicznie (od najnowszych) z linkami `h3`, autorami, datami, podsumowaniami i rozwijanymi abstraktami.

## 9. Importowanie i eksportowanie list czasopism

W **Ustawienia NVDA → OJS Monitor — Menedżer**:

- **Eksportuj listę...**: Zapisuje zarejestrowane czasopisma do pliku `.json` i informuje, ile czasopism wyeksportowano.
  - **Domyślne ustawienie bezpieczeństwa**: Klucze API są domyślnie **wykluczane** z eksportowanych plików, dzięki czemu możesz bezpiecznie udostępniać swoją listę czasopism. Zaznacz **Dołącz klucze API podczas eksportu** tylko wtedy, gdy tworzysz osobistą zaszyfrowaną lub prywatną kopię zapasową.
- **Importuj listę...**: Wczytuje czasopisma z pliku `.json`, weryfikuje adresy URL, pomija duplikaty i informuje, ile nowych czasopism zaimportowano.

Przykładowa struktura JSON:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Prywatność i korzystanie z sieci

- Dodatek łączy się wyłącznie z adresami URL czasopism OJS skonfigurowanymi przez użytkownika.
- Gdy dla czasopisma skonfigurowano klucz API, jest on przesyłany wyłącznie na serwer tego czasopisma w nagłówku HTTP `Authorization: Bearer <key>`.
- Nie są zbierane żadne dane telemetryczne, analityczne ani śledzące przez podmioty trzecie.
- Ustawienia lokalne są zapisywane w katalogu konfiguracji użytkownika NVDA (`ojs_monitor_storage.json`). W trybie bezpiecznym NVDA lub gdy zapis na dysku jest niedozwolony (`shouldWriteToDisk()` zwraca `False`), dodatek powstrzymuje się od zapisywania na dysku.

## 11. Ograniczenia

- **Panel prywatny** oraz **Przeglądarka numerów** korzystają z interfejsu OJS 3.x REST API (`/api/v1/submissions` oraz `/api/v1/issues`). Starsze instalacje OJS 2.x lub czasopisma z wyłączonym interfejsem REST API korzystają awaryjnie z kanałów RSS/Atom dla publicznych artykułów.
- **Wyszukiwanie globalne** wykonuje jedno lekkie zapytanie na czasopismo (kanał RSS2 dla czasopism publicznych lub `/api/v1/submissions`, gdy ustawiono klucz API), więc zakres wyszukiwania zależy od pozycji udostępnianych przez kanał lub API danego czasopisma.
- **Automatyczne powiadomienia o aktualizacjach w tle** są zarezerwowane w ustawieniach globalnych dla przyszłego wydania i nie wysyłają jeszcze powiadomień w tle.

## 12. Rozwiązywanie problemów

- **Uwierzytelnianie nie powiodło się (HTTP 401)**: Twój klucz API jest nieprawidłowy lub wygasł. Wygeneruj nowy klucz API w swoim profilu OJS i zaktualizuj go w ustawieniach NVDA.
- **Odmowa dostępu (HTTP 403)**: Twoje konto OJS lub klucz API nie ma uprawnień do dostępu do żądanego punktu końcowego.
- **Nieprawidłowy adres URL. Użyj http:// lub https://**: Upewnij się, że adres czasopisma zaczyna się od `https://` (lub `http://`) i zawiera prawidłową nazwę domeny.
- **Nie znaleziono kanału RSS**: Niektóre czasopisma wyłączają wtyczkę WebFeedGatewayPlugin. Jeśli potrzebujesz wyłącznie publicznego czytania, spróbuj podać bezpośredni adres URL kanału RSS lub Atom czasopisma, albo skonfiguruj klucz API, jeśli posiadasz konto.
- **Błąd połączenia / Przekroczenie czasu oczekiwania**: Sprawdź swoje połączenie z Internetem lub zweryfikuj w przeglądarce, czy serwer czasopisma jest obecnie dostępny.

## 13. Licencja i autor

- **Wersja**: 1.0.0
- **Autor**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Repozytorium**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Licencja**: GNU General Public License v2.0 (GPL-2.0)
