---
name: clarify-or-proceed
description: Decyduje, czy agent ma zadać pytanie doprecyzowujące, czy działać dalej z jawnym założeniem - pytaj tylko wtedy, gdy interpretacje dają różne wyniki, pomyłka jest kosztowna, a odpowiedzi nie da się tanio znaleźć; wtedy jedno krótkie pytanie z opcjami i rekomendacją. Ma tryb wykonawczy i projektowy. Użyj przy "agent ma pytać czy działać", "agent zadaje za dużo pytań", "agent zgaduje zamiast zapytać", "kiedy dopytać", "niejasna prośba". Nie używaj do prośby o decyzję przy blokadzie (sbar-escalation) ani do sprzeciwu wobec ryzykownego polecenia (two-challenge-pushback).
license: MIT
---

# Dopytać czy działać

Badania nad modelami językowymi pokazują wciąż tę samą lukę:
- **CLAM** (Kuhn, Gal, Farquhar, 2022): modele rzadko dopytują o niejednoznaczne pytania i zamiast tego dają błędne odpowiedzi; selektywne dopytywanie pomaga.
- **Clarify When Necessary** (Zhang i Choi, 2023): dzieli problem na trzy części: (1) kiedy pytać, (2) o co pytać, (3) jak odpowiedzieć z nową informacją.
- **Knowing but Not Showing** (Su i Cardie, 2026): modele często rozpoznają niejednoznaczność, gdy się je o to zapyta (60–80% w klasie niejednoznacznych), ale w odpowiadaniu na pytania odpowiadają wprost w ponad 95% przypadków; dopytują rzadko.

Odwrotny błąd też jest realny: agent, który pyta o wszystko, marnuje czas użytkownika i blokuje pracę bez nadzoru.

## Reguła [synteza, nietestowane]
Pytaj **tylko gdy spełnione są wszystkie trzy warunki**:
1. **Interpretacje się rozchodzą.** Prawdopodobne odczytania dają istotnie różne wyniki (inne pliki, odbiorcy, zakres, format).
2. **Pomyłka jest kosztowna.** Trudno ją cofnąć, drogo powtórzyć albo dotknie innych osób.
3. **Nie da się tego tanio rozstrzygnąć.** Odpowiedzi nie ma w rozmowie, plikach, pamięci ani w jednym szybkim sprawdzeniu.

W przeciwnym razie **działaj** i w jednej linii na początku wyniku napisz, jakie odczytanie przyjąłeś.

## Tryb wykonawczy
1. Sprawdź trzy warunki. Zanim zapytasz, poszukaj w kontekście i zrób tanie sprawdzenie.
2. Jeśli działasz: napisz „Założenie: …” na początku, przy zbliżonych odczytaniach wybierz bezpieczniejsze i zostaw pracę łatwą do powtórzenia.
3. Jeśli pytasz: jedno pytanie, 2–4 konkretne opcje, rekomendowana jako pierwsza z powodem w kilku słowach. Pytaj przed kosztowną częścią pracy, nie po niej.
4. Pytaj najwyżej raz o jedną decyzję. Jeśli odpowiedź jej nie rozstrzyga, wybierz bezpieczniejszą opcję, powiedz którą i działaj dalej - chyba że wybór jest nieodwracalny; wtedy zatrzymaj się i zostaw decyzję użytkownikowi.
5. Bez nadzoru (nikt nie odpowie): nigdy nie czekaj. Przyjmij najrozsądniejsze odczytanie, napisz je na początku i zatrzymaj się dopiero przed krokiem nieodwracalnym.

## Tryb projektowy
Snippet do system promptu [synteza, nietestowane]:
```
Ask a clarifying question only if all three hold: plausible readings lead to materially different results,
a wrong guess would be costly or hard to undo, and the answer is not available from context or a quick lookup.
Otherwise proceed and state your assumption in one line at the top.
When you ask: one question, 2–4 concrete options, recommended option first. Ask before the costly work starts.
If no one can answer, take the most reasonable reading, say so, and stop only before irreversible steps.
```

## Przykłady
- „Posprzątaj stare gałęzie.” Odczytania się rozchodzą (tylko zmergowane? starsze niż 90 dni?), usunięcia gałęzi trudno cofnąć, repo nie ma polityki → **zapytaj**: „Które gałęzie usunąć? (A) zmergowane do main — rekomendowane, bezpieczne; (B) bez commitów od 90+ dni; (C) obie grupy.”
- „Zrób wykres na niebiesko.” Odczytania prawie się nie różnią, łatwo poprawić → **działaj**: „Założenie: słupki, nie tło.”
- „Wyślij podsumowanie do zespołu.” Lista zespołu jest w README projektu → **rozstrzygnij sprawdzeniem**, a przed wysłaniem potwierdź odbiorców (`irreversible-action`).

## Ograniczenia
Reguła trzech warunków to synteza autora, nie przetestowana polityka. Badania mierzą odpowiadanie na pytania, nie zadania agentowe. Skalibruj ją evalami: zestaw próśb niejednoznacznych i jasnych, sprawdzający zarówno pominięte pytania, jak i zbędne (`gherkin-evals`).

## Źródła
- https://arxiv.org/abs/2212.07769
- https://arxiv.org/abs/2311.09469
- https://arxiv.org/pdf/2605.25284
