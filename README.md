# Animacje — indeks projektu

## Cel projektu

Projekt tworzy spójny świat animowany z powtarzalnymi bohaterami, scenografiami i materiałami referencyjnymi. Każda postać ma osobny opis kanoniczny oraz kartę wizualną. Żadna kolejna generacja nie może samodzielnie zmieniać cech zapisanych jako stałe.

## Pliki, które trzeba przeczytać przed pracą

1. `KANON_PRODUKCJI.md` — nadrzędne decyzje artystyczne, hierarchia źródeł i zasady zmian.
2. `HANDOFF_BLENDER.md` — instrukcja przygotowania postaci do Blendera, rigowania i animacji.
3. Opis konkretnej postaci.
4. Karta wizualna konkretnej postaci.
5. Referencje sceny, jeżeli zadanie dotyczy środowiska.

## Postacie

| Postać | Opis kanoniczny | Karta wizualna | Główna referencja |
|---|---|---|---|
| Monika / Monia | `Monia - kanoniczny opis postaci.md` | `Monia - karta wizualna.png`; roboczo: `Monia - karta sylwetki czyste ciało v1.png` | `Monia - karta popiersia twarzy.png` dla twarzy; 11 zdjęć z Google Drive dla rzeczywistego podobieństwa |
| Reven | `Reven - kanoniczny opis postaci.md` | `Reven - karta wizualna.png` | aktualna karta wizualna Reven |
| Zadziora | `ZADZIORA.md` | `ZADZIORA_clean_reference_v1.png` | `ZADZIORA_clean_reference_v1.png` |

## Pakiet Blenderowy

| Asset | Plik | Status |
|---|---|---|
| Instrukcja wersji | `BLENDER_ZADZIORA_v001.md` | gotowe |
| Skrypt sceny i blockoutu | `blender/Zadziora_base_v001.py` | gotowe do uruchomienia w Blenderze |
| Scena `.blend` | `blender/Zadziora_base_v001.blend` | do zapisania po uruchomieniu skryptu w Blenderze |
| Dopracowanie głowy | `BLENDER_ZADZIORA_v002.md` | gotowe |
| Skrypt głowy, piegów i włosów | `blender/Zadziora_head_refinement_v002.py` | gotowe do uruchomienia w Blenderze |
| Scena `.blend` v002 | `blender/Zadziora_head_refinement_v002.blend` | do zapisania po uruchomieniu skryptu w Blenderze |

Materiały pomocnicze Zadziory i wspólnego stylu znajdują się w `references/Zadziora/`. Karty tożsamości służą do kontroli twarzy i sylwetki; grafiki `STYLE_shared_*` służą wyłącznie do utrzymania wspólnego języka światła i prezentacji.

## Rozdzielenie Moniki i Reven

Monika jest właściwą osobą, której zdjęcia znajdują się w folderze `Monia` na TUTKOWYM Dysku. Reven jest osobną, stylizowaną bohaterką wymyśloną na podstawie wcześniejszej karty wizualnej. Nie wolno używać karty Reven jako referencji twarzy Moniki.

## Źródła prywatne

Zdjęcia Moniki nie są przechowywane w repozytorium GitHub. Są dostępne w udostępnionym folderze Google Drive:

`https://drive.google.com/drive/folders/1Y5EMt0BVmpDPUvTIHCrZnwAHoKYCRoXk?usp=sharing`

Folder `Monia` zawiera 11 zdjęć JPG. Przed pracą nad podobieństwem Moniki należy użyć tych zdjęć oraz karty `Monia - karta popiersia twarzy.png`.

## Zasada zmian

Zmiana wyglądu, proporcji, wzoru tatuażu, stroju bazowego, wzrostu lub stylu wymaga aktualizacji odpowiedniego opisu kanonicznego i karty wizualnej. Po zmianie trzeba wykonać commit do `https://github.com/Herdunio/Animacje.git`.

## Ostatni stan

- Monika: główna referencja twarzy to karta popiersia z frontem, trzema czwartymi i profilem. Robocza karta sylwetki 3D zakłada 170 cm, mniejszy biust, posturę Reven jako odniesienie pozy oraz czyste ciało zakryte pełnym strojem. Dostępny jest też wariant sceniczny brunetki z białą bielizną i marynarką w paski.
- Reven: aktualny strój to czarne skórzane spodnie, czarny koronkowy top, rozpięta ramoneska i wysokie czarne buty.
- Reven ma 170 cm.
- Zadziora ma 168 cm.
- Różnica 2 cm nie wymaga korekty w scenach wspólnych.
- Zadziora: pierwszy pakiet Blenderowy v001 znajduje się w `BLENDER_ZADZIORA_v001.md` oraz `blender/Zadziora_base_v001.py`.
