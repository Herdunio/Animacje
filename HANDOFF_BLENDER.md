# Handoff techniczny — Blender i animacja

**Cel:** przygotować spójne modele postaci do dalszego rigowania, animacji i renderu.

## Kolejność pracy

Nie zaczynaj od ubrania ani od tatuażu. Najpierw zablokuj skalę, sylwetkę, głowę i twarz. Ubrania oraz materiały nie naprawią błędnej tożsamości postaci.

1. Przeczytaj `README.md` i `KANON_PRODUKCJI.md`.
2. Przeczytaj opis wybranej postaci.
3. Otwórz główną kartę wizualną oraz kartę twarzy, jeśli istnieje.
4. Przygotuj scenę referencyjną z przodu, z boku i w trzech czwartych.
5. Ustaw jednostki metryczne i wzrost.
6. Zbuduj neutralną bazę ciała.
7. Zbuduj głowę i sprawdź profil.
8. Dodaj włosy, tatuaże, ubrania i materiały.
9. Zrób rig ciała i twarzy.
10. Wykonaj test pozy, mimiki i wspólnego ujęcia.
11. Dopiero potem przygotuj asset do renderu lub animacji.

## Ustawienia sceny

- Units: Metric.
- Unit Scale: 1.0.
- Długość sceny może być dowolna, ale pliki mają być uporządkowane według postaci.
- Nazwy kolekcji: `CHAR_Monia`, `CHAR_Reven`, `CHAR_Zadziora`.
- Nazwy głównych obiektów: `MESH_body`, `MESH_head`, `MESH_hair`, `MESH_clothes`, `MESH_tattoos`.
- Nazwy rigów: `RIG_Monia`, `RIG_Reven`, `RIG_Zadziora`.
- Zapisuj wersje jako `v001`, `v002` i tak dalej. Nie nadpisuj zatwierdzonej bazy.

## Referencje i osie

W widoku frontowym lewa strona postaci pozostaje lewą stroną postaci. Nie odwracaj obrazu bez odnotowania tego w scenie. Przy pracy z lustrzanym modyfikatorem sprawdź, czy tatuaże nie zostały odbite na drugą stronę.

W każdej scenie referencyjnej dodaj trzy obrazy lub plane'y:

- front;
- profil;
- trzy czwarte.

Referencja z Google Drive jest prywatna. Nie pakuj jej do publicznego repozytorium bez zgody. Do repozytorium trafiają karty produkcyjne i dokumentacja.

## Monika — plan modelowania

### Głowa

Modeluj głowę z neutralnym wyrazem twarzy. Najpierw ustaw owal twarzy, kości policzkowe, nos, usta, żuchwę i podbródek. Profil ma mieć pierwszeństwo przy ustawianiu grzbietu nosa, końcówki nosa i wysunięcia ust.

Główna karta twarzy to `Monia - karta popiersia twarzy.png`. Zdjęcia z folderu `Monia` na Google Drive służą do kontroli podobieństwa.

### Punkty kontrolne twarzy

- szerokość i wysokość czoła;
- linia grzywki;
- odległość między oczami;
- kształt powiek i kierunek spojrzenia;
- prosty nos z miękką końcówką;
- pełność górnej i dolnej wargi;
- lekko wydłużona żuchwa;
- miękki podbródek;
- pieprzyk nad lewą stroną górnej wargi.

Pieprzyk powinien być osobnym małym elementem tekstury lub geometrii, aby nie zniknął przy zmianie materiału skóry.

### Włosy

Włosy Moniki są miedziano-rude, do ramion lub nieco poniżej, z miękkimi falami i pełną grzywką. Zbuduj osobne pasma grzywki i większe grupy włosów. Nie używaj jednej gładkiej bryły bez przejść, bo twarz straci podobieństwo.

### Tatuaże

Tatuaże powinny być osobnymi teksturami na właściwych wyspach UV albo osobnymi, bardzo cienkimi powierzchniami zgodnymi ze skórą. Nie stosuj jednego odbitego materiału na obie strony ciała.

Dla Moniki zachowaj:

- duży czarno-szary tatuaż lewego ramienia i przedramienia;
- elementy przy lewym barku, obojczyku i górnej części klatki piersiowej;
- szeroki tatuaż wysoko na lewym udzie;
- mały tatuaż w okolicy pępka.

Kiedy wzór nie jest czytelny, zachowaj jego położenie, rozmiar i tonalność. Nie wymyślaj nowego symbolu.

## Reven — plan modelowania

Użyj `Reven - karta wizualna.png` jako źródła dla twarzy, sylwetki, włosów i stroju. Reven ma 1,70 m.

Strój bazowy:

- czarne skórzane spodnie;
- czarny koronkowy top z nieprzezroczystą podszewką;
- rozpięta czarna ramoneska;
- wysokie czarne buty na obcasie.

Tatuaże Reven są elementami jej własnego projektu. Nie przenoś na nią tatuażu Moniki przedstawiającego kruka z aniołem. Zachowaj tatuaż ornamentalno-roślinny na prawym ramieniu oraz szeroki ornamentalny tatuaż na lewym udzie zgodnie z kartą.

## Zadziora — plan modelowania

Użyj `ZADZIORA_clean_reference_v1.png` i `ZADZIORA.md`. Zadziora ma 1,68 m. Zachowaj rude włosy, piegi, zielone oczy, naturalną smukłą sylwetkę i strój warsztatowy: ciemnozieloną kurtkę, kremową koszulę, ciemne spodnie i brązowe buty.

## Rig ciała

Każda postać powinna mieć:

- kości stóp, podudzi, kolan, ud, miednicy i kręgosłupa;
- kości barków, ramion, przedramion i dłoni;
- kości szyi i głowy;
- kontrolery stóp i dłoni;
- kontroler główny całej postaci;
- ograniczenia kolan i łokci;
- kontrolę skali tylko tam, gdzie jest potrzebna do stylizacji.

Nie zmieniaj proporcji ciała skalowaniem kości podczas zwykłej animacji. Proporcje należą do modelu kanonicznego.

## Rig twarzy

Preferowany jest system blendshape/shape keys albo równoważny system korekt twarzy. Przygotuj co najmniej:

- neutral;
- blink_L i blink_R;
- smile;
- soft_smile;
- frown;
- mouth_open;
- mouth_wide;
- lip_pucker;
- brow_up_L i brow_up_R;
- brow_down_L i brow_down_R;
- jaw_open;
- cheek_raise;
- eye_look_L, eye_look_R, eye_look_up, eye_look_down.

Najpierw zatwierdź neutral. Każda mimika ma działać jako odchylenie od tej samej twarzy, a nie jako nowa twarz.

## Materiały

Skóra ma być matowa z delikatnym subsurface scattering. Nie przesadzaj z połyskiem, bo zmieni kształt twarzy. Włosy powinny mieć kontrolowany połysk i widoczne pasma. Tatuaże powinny być półmatowe i zintegrowane ze skórą.

Ubrania muszą mieć własne materiały:

- skóra: umiarkowany połysk, widoczna faktura, bez plastiku;
- koronka: osobna mapa lub geometryczny wzór z nieprzezroczystą warstwą bazową;
- tkanina: niższy połysk i miękkie załamania;
- metalowe elementy ramoneski: małe, kontrolowane refleksy.

## Test akceptacyjny modelu

Asset można uznać za gotowy do animacji, gdy:

- postać ma właściwy wzrost;
- neutralna twarz przypomina kartę referencyjną z przodu, z boku i z trzech czwartych;
- włosy mają właściwy kolor i grzywkę;
- pieprzyk Moniki jest widoczny i po właściwej stronie;
- tatuaże są po właściwych stronach;
- ubranie nie zmienia sylwetki w sposób sprzeczny z opisem;
- rig pozwala chodzić, siadać, podnosić ręce i patrzeć;
- podstawowe mrugnięcie i uśmiech nie deformują twarzy;
- Reven i Zadziora mogą stać obok siebie bez nienaturalnej różnicy skali;
- plik ma poprawne nazwy, wersję i opis zmiany.

## Reguła publikacji

Przed commitem sprawdź, czy aktualizujesz opis kanoniczny, jeśli zmieniła się cecha postaci. W repozytorium trzymaj karty, dokumentację, pliki referencyjne i wersje zatwierdzone. Prywatne zdjęcia Moniki pozostają na Google Drive, chyba że użytkownik wyraźnie zdecyduje inaczej.
