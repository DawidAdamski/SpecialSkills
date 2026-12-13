---
name: aviation-checklists
description: Projektuje checklisty dla agentów i ludzi wg praktyki lotniczej - tryb DO-CONFIRM albo READ-DO, punkt pauzy, 5–9 krytycznych punktów jako sprawdzalne stany. Użyj przy "zaprojektuj checklistę", "zrób checklistę przed wydaniem", "runbook", "procedura awaryjna", "lista kontrolna dla zespołu", "co sprawdzać przed commitem". Nie używaj do samego wykonania akcji nieodwracalnej (irreversible-action ma gotowe listy).
license: MIT
---

# Projektowanie checklist: DO-CONFIRM i READ-DO

Raport NASA (Degani i Wiener, NASA CR-177549, 1990) wskazuje niewłaściwe użycie lub pominięcie checklisty jako przyczynę lub czynnik w kilku wypadkach. Barshi i in. (NASA TM 2016): tryb wykonania to część projektu procedury, a weryfikacja krzyżowa przez dwie osoby jest odporniejsza. Rozróżnienie trybów z „The Checklist Manifesto” (Gawande) - znane ze źródła wtórnego, niezweryfikowane w oryginale:

| Tryb | Jak działa | Kiedy |
|---|---|---|
| **DO-CONFIRM** | wykonujesz z pamięci, w punkcie pauzy potwierdzasz listę | rutyna; krótka lista przed krokiem nieodwracalnym |
| **READ-DO** | czytasz punkt, wykonujesz, następny | rzadkie procedury: odtworzenie po awarii, migracja produkcji |

## Zasady projektowania
1. Wybierz tryb i nazwij go w nagłówku.
2. Zdefiniuj punkt pauzy (np. „przed `git push`”, „przed `terraform apply`”).
3. 5–9 punktów [ze źródła wtórnego]. Tylko krytyczne i często pomijane.
4. Każdy punkt to sprawdzalny stan („testy przeszły: N/N”), nie czynność do rozważenia („pomyśl o testach”).
5. Krótkie zdania, czasownik lub stan na początku (skill `ste-writing-style`).
6. Punkt nie do spełnienia = stop i zgłoszenie, nie pominięcie.
7. Każdy punkt musi dać się spełnić w momencie pauzy. Nie wpisuj kroków, które w procedurze następują później.
8. Dla agenta: wymagaj wypisania listy z wynikiem przy każdym punkcie, zamiast „sprawdziłem wszystko”.
9. Agent, który sam pisze checklistę i sam ją odhacza, kontroluje się słabo. Krytyczne listy projektuj z góry i daj je do sprawdzenia drugiemu agentowi lub człowiekowi.

## Szablon
```
## <Nazwa> — DO-CONFIRM | pauza: <moment>
- [ ] <stan 1> — wynik: ...
- [ ] <stan 2> — wynik: ...
Jeśli którykolwiek punkt nie jest spełniony: STOP, zgłoś (bluf-report albo sbar-escalation).
```

## Przykład: przed wydaniem (DO-CONFIRM, pauza przed `git tag`)
```
- [ ] Testy: wszystkie przeszły (podaj liczbę)
- [ ] Changelog ma wpis dla tej wersji
- [ ] Migracje przejrzane i odwracalne albo z kopią
- [ ] Komenda rollbacku znana i zapisana
- [ ] Sekrety nie trafiły do diffu ani logów
- [ ] Wersja w kodzie = wersja w tagu
```

## Ograniczenia
Brak badań na agentach LLM. Za długa checklista jest odhaczana bez czytania - u ludzi i u modeli.

## Źródła
- https://ntrs.nasa.gov/citations/19910017830
- https://hsi.arc.nasa.gov/publications/Barshi_Procedure_Checklist_Design_NASA_TM_2016.pdf
- https://grahammann.net/book-notes/the-checklist-manifesto-atul-gawande
