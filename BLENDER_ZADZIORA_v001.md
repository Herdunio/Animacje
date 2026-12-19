# Zadziora — pakiet Blenderowy v001

**Status:** blockout techniczny, nie jest jeszcze zatwierdzonym modelem produkcyjnym.

## Cel wersji

Pierwszy etap przygotowania Zadziory do modelowania w Blenderze. Wersja blokuje skalę, strukturę sceny, nazwy kolekcji, referencje i podstawowy proxy rig bez zmieniania kanonicznych cech bohaterki.

## Źródła kanoniczne

- `ZADZIORA.md`
- `ZADZIORA_clean_reference_v1.png`
- `references/Zadziora/Zadziora_face_identity_reference.png`
- `references/Zadziora/Zadziora_face_body_sheet.png`
- `references/Zadziora/STYLE_shared_szyderczy_bohater.png`
- `references/Zadziora/STYLE_shared_workshop_lighting.png`
- `HANDOFF_BLENDER.md`
- `KANON_PRODUKCJI.md`
- karta referencyjna twarzy i arkusz postaci z wcześniejszych prac zapisanych w historii projektu

## Ustalone cechy zachowane w scenie

- dorosła rudowłosa bohaterka;
- jasna skóra, piegi i zielone oczy;
- niedbały kok z luźnymi pasmami;
- smukła, naturalna sylwetka;
- wysokość sceny: **1,68 m**;
- ciemnozielona kurtka robocza;
- kremowa koszula;
- ciemne spodnie;
- brązowe buty robocze.

## Zawartość skryptu

`blender/Zadziora_base_v001.py` tworzy:

- jednostki metryczne i scenę testową;
- kolekcje `CHAR_Zadziora`, `CHAR_Zadziora_BODY`, `CHAR_Zadziora_HEAD`, `CHAR_Zadziora_HAIR`, `CHAR_Zadziora_CLOTHES`;
- kolekcję `REF_Zadziora` z referencją frontową oraz kartami twarzy/sylwetki, jeśli pliki są dostępne w katalogu repozytorium;
- proxy głowy, włosów, ciała, ubioru i obuwia;
- bazowy armature `RIG_Zadziora`;
- materiały bazowe skóry, włosów, oczu, kurtki, koszuli, spodni i butów;
- światło i kamerę do testu skali.

Grafiki `STYLE_shared_*` są materiałem pomocniczym do zachowania wspólnego języka oświetlenia i stylu scen, a nie zmianą tożsamości Zadziory.

## Uruchomienie w Blenderze

1. Otwórz Blender.
2. Uruchom `blender/Zadziora_base_v001.py` przez **Scripting → Run Script**.
3. Zapisz scenę jako `blender/Zadziora_base_v001.blend`.
4. Sprawdź front, profil i 3/4 przed rozpoczęciem sculptu głowy.

## Ważne ograniczenie

To jest techniczny blockout. Nie zatwierdza jeszcze podobieństwa twarzy, włosów ani finalnych materiałów. Następny etap to:

1. neutralna głowa i profil;
2. dopasowanie piegów, oczu, nosa i ust do zaakceptowanych kart;
3. włosy z osobnymi pasmami;
4. właściwa kurtka i ubranie;
5. skin shader i włosy produkcyjne;
6. skinning oraz shape keys mimiki;
7. test wspólnej skali z Reven i Monią.

## Zasada wersjonowania

Nie nadpisywać nienaruszalnej referencji ani zatwierdzonego blockoutu. Kolejne zmiany zapisywać jako `v002`, `v003` itd. Każda zmiana cechy kanonicznej wymaga aktualizacji `ZADZIORA.md` i odpowiedniej dokumentacji projektu.
