---
name: chain-delegation
description: Łańcuch delegowania pracy do wielu subagentów - decyzja czy delegować, podział MECE, briefy z odziedziczonymi granicami, jeden format zwrotu, odbiór z kontrolą faktów, synteza i eskalacja przy blokadzie. Użyj przy "rozdziel to na agentów", "zaprojektuj system wieloagentowy", "orkiestrator i subagenci", "deleguj i zbierz wyniki", "multi-agent workflow". Nie używaj do napisania pojedynczego polecenia dla jednego subagenta (subagent-brief) ani do wyboru formatu, w jakim subagenci odsyłają wyniki (bluf-report).
license: MIT
---

# Łańcuch: delegowanie

Kolejność: **podział MECE → subagent-brief → bluf-report (format w briefie) → odbiór → synteza → sbar-escalation przy blokadzie**.
Cel: subagenci nie dublują pracy, znają wspólne decyzje i granice, wracają w jednym formacie, a orkiestrator sprawdza nie tylko formę, ale i treść.

## Kroki
1. **Czy delegować.** Domyślnie jeden agent (Cognition). Deleguj tylko niezależne podzadania, które nie wymagają wspólnych bieżących decyzji.
2. **Podział MECE.** Jedna oś podziału (np. dostawca, region, etap). Test rozłączności: czy jakiś element trafiłby do dwóch części? Test kompletności: czy czegoś brakuje? (szczegóły w `minto-report`).
3. **Briefy** - skill `subagent-brief`, jeden na podzadanie. W każdym: te same „decyzje już podjęte”, te same HARD LIMITS (odziedziczone po orkiestratorze) i niezachodzące zakresy.
4. **Format zwrotu** - wklej do każdego briefu szablon trybu 1 ze skilla `bluf-report`. Blokada wraca w tym samym formacie: STATUS: blocked + DECISION NEEDED.
5. **Odbiór - forma.** Dla każdego raportu: wszystkie pola wypełnione (puste = „none”), fakty mają źródła, decyzje subagenta nie kłócą się z decyzjami innych.
6. **Odbiór - treść.** Streść raport jednym zdaniem i porównaj z MISSION z briefu. Sprawdź wyrywkowo co najmniej jedno kluczowe twierdzenie lub artefakt na raport (otwórz źródło, uruchom test, obejrzyj plik).
7. **Braki.** Zadaj pytanie zwrotne temu samemu subagentowi, jeśli środowisko na to pozwala. Jeśli subagent już zakończył pracę, uruchom nowego z zawężonym briefem. Nie zgaduj brakujących danych.
8. **Synteza** - połącz raporty w jeden wynik (`minto-report` dla czytelnika spoza zadania albo `bluf-report` dla zleceniodawcy). Konflikty między subagentami pokaż jawnie.
9. **Eskalacja** - jeśli decyzja przekracza uprawnienia orkiestratora: `sbar-escalation`.

## Wynik
Briefy (do logu), raporty subagentów, lista braków i konfliktów, wyniki kontroli z kroku 6, raport końcowy.

## Wymaga skilli
`subagent-brief`, `bluf-report`, `minto-report`, `sbar-escalation`. Bez nich: kroki 3–4 wykonaj według szablonów z README.

## Ryzyka
System wieloagentowy kosztuje wielokrotnie więcej tokenów (Anthropic: ~15× względem czatu). W studium przypadku ChatDev (MAST) krok weryfikacji celu dał +15,6%, więcej niż zmiana ról i przepływu (+9,4%); to jeden system, ale stąd nacisk na krok 6.
