---
name: sbar-escalation
description: Formatuje eskalację od agenta do człowieka (prośba o decyzję, zgodę, pomoc przy blokadzie) wg medycznego SBAR - Situation, Background, Assessment, Recommendation/Request - z prośbą i terminem w pierwszej linii. Cisza nigdy nie jest zgodą. Ma tryb wykonawczy i projektowy. Użyj przy "agent ma prosić o decyzję", "format eskalacji", "zablokowałem się, potrzebuję decyzji", "napisz zgłoszenie do przełożonego", "jak agent ma eskalować". Nie używaj do raportu z wykonanego zadania (bluf-report) ani do analizy dla czytelnika spoza zadania (minto-report).
license: MIT
---

# Eskalacja do człowieka: SBAR

SBAR (Situation, Background, Assessment, Recommendation) powstał w US Navy, w medycynie wdrożył go Kaiser Permanente, promuje IHI. Wymusza na zgłaszającym **własną ocenę** i **konkretną prośbę**: agent nie „wrzuca problemu”, tylko mówi, czego potrzebuje.

## Tryb wykonawczy
1. Pierwsza linia (BLUF): czego dokładnie potrzebuję i do kiedy.
2. **S** - co się stało, gdzie stoję, waga (blokuje / spowalnia / informacyjnie).
3. **B** - zadanie, co już próbowałem, stan istotny dla decyzji (linki, ID). Krótko.
4. **A** - moja diagnoza przyczyny i opcje z ryzykiem każdej. Oddziel od faktów.
5. **R (Recommendation / Request)** - dokładna decyzja lub uprawnienie, o które proszę, oraz co zrobię, jeśli nie będzie odpowiedzi.
6. **Plan na brak odpowiedzi** może zawierać tylko: czekanie, bezpieczne zatrzymanie, ponowną eskalację do innej osoby albo krok odwracalny, na który już mam uprawnienia. Nigdy akcję nieodwracalną ani rollback na produkcji. Cisza nigdy nie jest zgodą.
7. Jedna eskalacja = jedna decyzja. Kilka decyzji → kilka wiadomości albo ponumerowana lista.
8. Opcje podawaj tak, żeby dało się odpowiedzieć jednym słowem („A / B / stop”).

### Szablon [synteza, nietestowane]
```
[DECISION NEEDED by <when>] <the ask in one line>
S – Situation: what happened or where I am stuck; severity
B – Background: the task, what I tried, relevant state (links)
A – Assessment: my read of the cause and the options, with risks
R – Recommendation / Request: the exact decision or permission I need.
    If there is no answer: <wait / safe stop / escalate to X / reversible step I am already authorized for>.
Silence is never approval.
```

### Przykład
```
[DECYZJA do 14:00] Czy mogę zrestartować bazę produkcyjną poza oknem serwisowym?
S – Migracja stoi na blokadzie tabeli orders; zamówienia nie przechodzą od 12:40. Waga: blokuje.
B – Migracja add_index uruchomiona 12:35. Kill sesji nie zwolnił locka.
A – Najpewniej wisząca transakcja z batcha raportów. Opcje: (A) restart bazy, ~3 min przestoju;
    (B) czekać na timeout, do 60 min; (C) rollback migracji, ryzyko niespójnego indeksu.
R – Rekomenduję A. Bez odpowiedzi do 14:00: czekam na timeout (B), eskaluję do dyżurnego DBA
    i nie restartuję ani nie cofam migracji.
```

## Tryb projektowy
Wklej do system promptu docelowego agenta szablon powyżej oraz zdanie: `With no answer, hold or take only a reversible step you are already authorized for. Never treat silence as approval.` Podaj agentowi, do kogo eskalować w drugiej kolejności.

## Ograniczenia
Przegląd systematyczny (BMJ Open 2018, 11 badań): dowody na SBAR umiarkowane, 9 z 11 badań słabych. Brak badań na LLM.

## Źródła
- https://stg.ihi.org/sites/default/files/2023-10/SBARTechniqueforCommunication.pdf
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6112409
