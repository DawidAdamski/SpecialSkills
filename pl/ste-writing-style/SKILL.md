---
name: ste-writing-style
description: Pisze lub przepisuje tekst techniczny wg wybranych reguł pisania Simplified Technical English (ASD-STE100), stosowanych w około 80% - krótkie zdania, strona czynna, jedna instrukcja na zdanie, jeden termin na jedno pojęcie. Użyj przy "uprość tekst techniczny", "napisz instrukcję krok po kroku prostym językiem", "przepisz procedurę serwisową", "napisz w stylu STE", "tekst dla nienatywnych czytelników". Nie używaj do ustalania poziomów obowiązku w regułach (rfc2119-keywords) ani do wymagań (ears-requirements).
license: MIT
---

# Styl STE (wg ASD-STE100, w ~80%)

ASD-STE100 to kontrolowany angielski z dokumentacji obsługi samolotów (AECMA/ASD, od 1985; Issue 9 z 2025: 53 reguły pisania i słownik około 900 zatwierdzonych słów). Ten skill **nie** zapewnia zgodności ze standardem i nie zawiera jego słownika. Bierze dyscyplinę zdania, bo słownik nie zna terminów IT, a ścisła zgodność psuje treść techniczną. ASD nie popiera żadnego narzędzia AI.

## Kiedy
- Instrukcje i procedury dla ludzi (runbooki, kroki serwisowe, README dla operatorów).
- Reguły i system prompty, w których dwuznaczność między regułami jest kosztowna.
- Tekst dla czytelników, dla których język tekstu nie jest pierwszym.

## Reguły (trzon)
1. Procedura: zdanie najwyżej 20 słów. Opis: najwyżej 25.
2. Jedno zdanie = jedna instrukcja. Tryb rozkazujący w krokach.
3. Strona czynna („Restart the service”, nie „The service should be restarted”).
4. Jedno słowo = jedno znaczenie. Jeden termin na jedno pojęcie w całym tekście, bez synonimów dla urozmaicenia.
5. Proste, częste słowa zamiast frazali i idiomów („start” zamiast „kick off”).
6. Ostrzeżenia przed krokiem, którego dotyczą. **WARNING** - ryzyko dla ludzi, **CAUTION** - ryzyko dla sprzętu lub danych. Ostrzeżenie zaczyna się od polecenia, a dopiero potem podaje skutek.
7. Krok warunkowy: warunek na początku („If the test fails, stop the deploy.”).
8. Akapit opisowy: jeden temat, zdanie tematyczne na początku.

## Tekst po polsku
STE dotyczy angielskiego. Dla polskiego stosuj te same reguły jako analogię: krótkie zdania, strona czynna, jeden termin. Nie wstawiaj angielskich etykiet do polskiego tekstu - użyj „UWAGA” / „OSTRZEŻENIE”.

## Czego nie poświęcać
- Terminów technicznych (nazwy narzędzi, API, flag), nawet spoza słownika STE.
- Zastrzeżeń, warunków i wyjątków.
- Naturalnego brzmienia: jeśli reguła daje tekst „jak robot”, odpuść regułę, nie sens.

## Procedura
1. Wypisz terminy kluczowe i wybierz po jednym dla każdego pojęcia.
2. Podziel długie zdania na kroki. Policz słowa w krokach.
3. Zamień stronę bierną na czynną.
4. Sprawdź, czy żaden warunek ani ostrzeżenie nie zginęło.

## Przykład ostrzeżenia
```
CAUTION: Tell the users to save their work. The restart closes all open sessions.
1. Stop the service.
```

## Snippet do promptu [synteza, nietestowane]
```
Write about 80% of the way to Simplified Technical English (ASD-STE100) writing rules:
short sentences (max 20 words for steps, 25 for descriptions), active voice,
one instruction per sentence, one term for one concept, common words.
Keep technical terms and all caveats. Do not trade accuracy or natural flow for strict compliance.
```

## Uczciwie o dowodach
- SPECIALEX (EMNLP Findings 2024): modele dobrze stosują leksykon STE (GPT-4o ~0,82), więc umieją *pisać* w STE.
- Nikt nie zmierzył, czy prompt napisany w STE poprawia wykonywanie instrukcji przez model.
- „80%” przypisywane Karpathy'emu nie ma pierwotnego źródła.

## Źródła
- https://en.wikipedia.org/wiki/Simplified_Technical_English
- https://aclanthology.org/2024.findings-emnlp.52.pdf
- https://www.asd-europe.org/news-media/publications/asd-position-papers/asd-ste100-simplified-technical-english-and-artificial-intelligence-ai/
