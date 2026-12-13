---
name: minto-report
description: Układa analizę, rekomendację albo raport końcowy dla czytelnika spoza zadania wg Minto Pyramid Principle (najpierw wniosek, potem argumenty, SCQ na wejściu) i dzieli problem MECE (rozłącznie i wyczerpująco). Użyj przy "rekomendacja dla zarządu", "napisz analizę z wnioskiem", "ułóż argumentację", "piramida Minto", "MECE", "podziel problem na rozłączne części". Nie używaj do raportu z wykonanego zadania dla zleceniodawcy (bluf-report) ani do prośby o decyzję teraz (sbar-escalation).
license: MIT
---

# Minto Pyramid + MECE

- **Pyramid Principle** (Barbara Minto, McKinsey): najpierw myśl podsumowująca, potem idee, które ją wspierają. Każdy poziom podsumowuje poziom niżej.
- **SCQ** na wejściu: Situation (co czytelnik już wie), Complication (co się zmieniło), Question (na jakie pytanie odpowiada dokument) → Answer.
- **MECE**: grupy rozłączne (Mutually Exclusive) i wyczerpujące (Collectively Exhaustive).

## Kto jest czytelnikiem
Ktoś spoza zadania, kto ma zrozumieć wniosek i go przyjąć albo odrzucić: zarząd, klient, zespół. Raport z wykonanej pracy dla zleceniodawcy → `bluf-report`.

## Procedura - raport
1. Zapisz pytanie, na które raport odpowiada (Q).
2. Napisz odpowiedź w 1–2 zdaniach. To pierwszy akapit.
3. Wypisz argumenty wspierające (zwykle kilka; liczba 3–5 to [synteza], nie reguła Minto). Sprawdź MECE.
4. Pod każdym argumentem: dowody, liczby, źródła. Przy ocenach niepewnych użyj skali z `icd203-uncertainty`.
5. Na końcu: zastrzeżenia, luki, następne kroki.
6. Test: czy ktoś, kto przeczyta tylko pierwszy akapit i nagłówki, zna wniosek?

## Procedura - podział MECE
Używana też przez `chain-delegation` i `chain-research`.
1. Wybierz jedną oś podziału (etap procesu, region, typ ryzyka). Nie mieszaj osi na jednym poziomie.
2. Test ME: czy jakiś element trafiłby do dwóch części? Test CE: czy czegoś brakuje?
3. „Inne” tylko jeśli naprawdę potrzebne, z opisem, co tam trafia.

## Szablon raportu
```
# <Tytuł = wniosek, nie temat>
<Odpowiedź w 1–2 zdaniach. SCQ w jednym akapicie, jeśli czytelnik potrzebuje kontekstu.>
## <Argument 1 jako zdanie twierdzące>
<dowody>
## <Argument 2> ...
## Zastrzeżenia i luki
## Następne kroki (kto, co)
```

## Ograniczenia
MECE nie usuwa zbędnych elementów: podział może być kompletny i nadal zawierać rzeczy bez znaczenia. Piramida źle pasuje do tekstów eksploracyjnych bez jednego wniosku. Brak badań na LLM; to praktyka konsultingowa.

## Źródła
- https://lethain.com/pyramid-principle/
- https://en.wikipedia.org/wiki/MECE_principle
