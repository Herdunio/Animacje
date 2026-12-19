# Zadziora — dopracowanie głowy v002

**Status:** refinement blockout do przeglądu w Blenderze; nie jest jeszcze finalnym sculptem produkcyjnym.

## Zakres

Wersja v002 rozwija techniczny blockout v001 bez zmiany kanonu Zadziory. Skrypt `blender/Zadziora_head_refinement_v002.py`:

- uruchamia bazę v001, jeżeli scena nie została jeszcze utworzona;
- przebudowuje neutralną głowę i podstawowe proporcje twarzy;
- dodaje oczy, tęczówki, brwi, nos i usta;
- dodaje stabilnie nazwane punkty piegów na nosie i policzkach;
- rozwija kok oraz sześć grup luźnych pasm włosów;
- tworzy kolekcję `GUIDES_Zadziora_FACE` z punktami kontrolnymi do dalszego sculptu;
- zachowuje skalę postaci 1,68 m i strukturę `RIG_Zadziora`.

## Źródła

- `ZADZIORA.md`
- `ZADZIORA_clean_reference_v1.png`
- `references/Zadziora/Zadziora_face_identity_reference.png`
- `references/Zadziora/Zadziora_face_body_sheet.png`
- `HANDOFF_BLENDER.md`
- `KANON_PRODUKCJI.md`

Grafiki stylu wspólnego z katalogu `references/Zadziora/STYLE_shared_*` pozostają kontrolą światła i języka sceny; nie służą do zmiany tożsamości twarzy.

## Uruchomienie

1. Otwórz Blender.
2. Uruchom `blender/Zadziora_head_refinement_v002.py`.
3. Zapisz wynik jako `blender/Zadziora_head_refinement_v002.blend`.
4. Sprawdź front, 3/4 i profil.
5. Nie zatwierdzaj jeszcze geometrii bez porównania z referencją twarzy.

## Kryterium następnego przeglądu

Przed przejściem do v003 trzeba ocenić:

- czy profil nosa, ust i podbródka jest zgodny z kartą;
- czy szerokość oczu i linia brwi nie zmieniły tożsamości;
- czy piegi są położone w tej samej strefie co na karcie;
- czy kok i luźne pasma zachowują ustalony wygląd;
- czy Zadziora nadal dobrze skaluje się względem Reven i Monii.

Wszelkie świadome zmiany cech postaci wymagają aktualizacji `ZADZIORA.md` przed publikacją kolejnej wersji.
