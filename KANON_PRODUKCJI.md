# Kanon produkcji projektu Animacje

**Wersja:** 1.0
**Data:** 2026-12-11
**Repozytorium:** `https://github.com/Herdunio/Animacje.git`

## Jak czytać ten plik

Ten dokument jest instrukcją przejęcia projektu przez kolejnego Manusa lub człowieka bez dostępu do historii rozmów. Opisuje decyzje, które mają pierwszeństwo przed domysłami generatora, modelarza lub animatora.

Jeżeli karta wizualna i opis tekstowy różnią się, najpierw sprawdź datę oraz status. Nowszy opis kanoniczny wyjaśnia, czy różnica jest zamierzona. Nie poprawiaj samodzielnie postaci na podstawie gustu.

## Hierarchia źródeł

Dla każdej postaci stosuj tę kolejność:

1. Najnowsza decyzja użytkownika zapisana w opisie kanonicznym.
2. Najnowsza karta wizualna przypisana do tej postaci.
3. Prywatne zdjęcia źródłowe, jeżeli postać jest oparta na konkretnej osobie.
4. Starsze obrazy i pliki pomocnicze.
5. Domyślna interpretacja modelu.

Ostatni punkt wolno stosować tylko tam, gdzie dokumentacja nie ustala szczegółu.

## Trzy różne kategorie materiałów

**Źródło rzeczywiste:** zdjęcia Moniki z TUTKOWEGO Dysku. Służą do zachowania podobieństwa osoby.

**Karta kanoniczna:** tekstowy opis cech, których nie wolno zmieniać bez decyzji.

**Karta wizualna:** obraz produkcyjny pokazujący sposób interpretacji postaci. Nie zastępuje zdjęć rzeczywistej osoby, kiedy zadanie dotyczy Moniki.

## Monika / Monia

Monika jest właściwą osobą z prywatnego folderu `Monia`. W dokumentacji projektowej używa się skrótu „Monia”, ale nie oznacza to nowej fikcyjnej bohaterki.

### Priorytet przy tworzeniu twarzy

Najpierw użyj `Monia - karta popiersia twarzy.png`. Następnie porównaj wynik z prywatnymi zdjęciami z Google Drive. Karta popiersia jest roboczą interpretacją twarzy, a zdjęcia pozostają źródłem podobieństwa.

### Cechy, które muszą pozostać stałe

- dorosła kobieta;
- jasna skóra;
- miedziano-rude lub kasztanowo-rude włosy;
- miękkie fale i pełna grzywka;
- jasne zielonoszare oczy;
- lekko wydłużony owal twarzy;
- delikatne, ale widoczne kości policzkowe;
- prosty, smukły nos z miękko zaokrągloną końcówką;
- pełne naturalne usta;
- miękka linia żuchwy i zaokrąglony podbródek;
- mały ciemny pieprzyk nad lewą stroną górnej wargi;
- naturalne proporcje twarzy i sylwetki;
- tatuaże pozostają po właściwych stronach ciała.

### Robocza karta sylwetki

Karta `Monia - karta sylwetki czyste ciało v1.png` jest roboczą kartą sylwetki w stylizowanym filmowym 3D. Przyjmuje 170 cm jako założenie produkcyjne, mniejszy naturalny biust i posturę Reven wyłącznie jako odniesienie pozy. Strój zakrywa oba uda, a ciało w tej karcie jest czyste i pozbawione widocznych tatuaży. Ogólny kanon tatuaży Moniki pozostaje bez zmian.

Wariant `Monia - karta wariantu brunetka biala bielizna paski.png` jest osobnym wariantem scenicznym. Zmienia wyłącznie włosy, brwi, makijaż i strój: ciemne włosy, ciemne brwi, ostrzejszy makijaż, ciemniejsza szminka, biała bielizna i marynarka w pionowe paski. Nie zmienia tożsamości ani bazowych proporcji Moniki.

### Czego nie robić

Nie używać karty Reven jako referencji Moniki. Nie robić z Moniki generycznej modelki, nie powiększać oczu, nie wyostrzać żuchwy, nie zmieniać nosa, nie usuwać pieprzyka i nie przenosić go na drugą stronę. Nie zmieniać rudych włosów na czarne, blond lub jaskrawo czerwone.

## Reven

Reven jest osobną fikcyjną bohaterką. Jej tożsamość wynika z pliku `Reven - kanoniczny opis postaci.md` i karty `Reven - karta wizualna.png`.

Reven ma 170 cm wzrostu. Jej aktualny strój to czarne skórzane spodnie, czarny koronkowy top z podszewką, rozpięta czarna ramoneska i wysokie czarne buty. Jej tatuaże są dokładnie tymi, które widnieją na karcie Reven. Nie wolno zastępować ich osobistym tatuażem Moniki przedstawiającym kruka z aniołem.

## Zadziora

Zadziora ma 168 cm wzrostu. Jej bazą jest `ZADZIORA_clean_reference_v1.png`, a opisem `ZADZIORA.md`. Ma rude włosy, piegi, zielone oczy i roboczy strój warsztatowy. Różnica 2 cm między Zadziorą i Reven jest zamierzona i nie przeszkadza we wspólnych scenach.

## Wzrost i skala scen

W Blenderze pracuj w jednostkach metrycznych. Przyjmij, że 1 Blender Unit oznacza 1 metr. Ustaw wysokość głowy postaci na wysokości wynikającej z jej wzrostu, a nie odwrotnie.

- Reven: 1,70 m.
- Zadziora: 1,68 m.
- Monika: dla bieżącej karty sylwetki przyjęto roboczo 1,70 m. Nie traktuj tej liczby jako pomiaru ze zdjęcia.

## Wspólne zasady wizualne

Postacie mają występować w jednym świecie. Zachowuj podobny poziom stylizacji, miękkie filmowe światło, czytelne materiały i naturalną anatomię. Styl renderu może zmieniać się między projektem 3D, ilustracją i animacją, ale charakterystyczne cechy postaci nie mogą zmieniać się razem ze stylem.

Nie twórz nowych wersji referencyjnych tylko dlatego, że generator wykonał inną twarz. Najpierw popraw prompt, referencję lub model. Nową wersję kanoniczną tworzy się dopiero po decyzji projektowej.

## Procedura przed zatwierdzeniem nowego assetu

1. Ustal, dla której postaci powstaje asset.
2. Otwórz jej opis kanoniczny i aktualną kartę.
3. Sprawdź stronę ciała, wzrost, włosy, twarz, tatuaże i strój.
4. Wykonaj asset.
5. Porównaj go z kartą bez poprawiania cech na oko.
6. Jeśli zmiana jest zamierzona, zaktualizuj opis.
7. Dodaj plik do repozytorium i wykonaj commit.
8. W commicie opisz zmianę jednym zdaniem.

## Obowiązek aktualizacji po każdej postaci

Po utworzeniu każdej nowej postaci trzeba zaktualizować jej opis kanoniczny, kartę wizualną, `README.md`, `KANON_PRODUKCJI.md` oraz `DECYZJE_PROJEKTOWE.md`, jeśli nowa postać wprowadza nową zasadę świata. Po każdej istotnej zmianie istniejącej postaci wykonaj ten sam zestaw aktualizacji. Nie zostawiaj wiedzy o postaci wyłącznie w rozmowie.

## Decyzje, których nie wolno dopowiadać

Nie dopisuj wieku liczbowego, miejsca zamieszkania, historii osobistej, osobowości psychologicznej, dokładnego wzoru nieczytelnego tatuażu ani wzrostu Moniki, jeśli użytkownik tego nie zatwierdził. Można zaproponować wariant, ale propozycja nie staje się kanonem bez akceptacji.
