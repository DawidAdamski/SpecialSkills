---
name: decision-record
description: Pisze Architecture Decision Records (ADR) wg formatu Michaela Nygarda z dodatkami MADR - jedna decyzja na plik, kontekst, rozważane opcje, decyzja, konsekwencje, status - trzymane w repozytorium, żeby kolejne sesje agenta nie otwierały rozstrzygniętych spraw. Użyj przy "napisz ADR", "zapisz tę decyzję", "architecture decision record", "dlaczego wybraliśmy X - zapisz to", "udokumentuj decyzję w repo". Nie używaj do przekazania sesji (context-handoff), commitów (agent-commits) ani ogólnych notatek wiedzy (rag-ready-notes).
license: MIT
---

# Rekord decyzji (ADR)

- **Michael Nygard, „Documenting Architecture Decisions” (2011)** wprowadził Architecture Decision Record: krótki plik tekstowy na każdą decyzję z polami Title, Status, Context, Decision i Consequences, trzymany razem z kodem.
- **MADR** (Markdown Architectural / Any Decision Records) dodaje czynniki decyzji, rozważane opcje i ich plusy i minusy.

Dlaczego to pasuje do agentów: każda nowa sesja zaczyna bez pamięci wcześniejszego rozumowania. Uwaga Cognition, że „actions carry implicit decisions”, dotyczy też kolejnych sesji. Rekord w repozytorium to najtańszy sposób, żeby decyzja była jawna i żeby następny agent jej nie cofnął.

## Kiedy pisać
- Decyzję trudno albo drogo odwrócić (magazyn danych, protokół, framework, model danych, granica bezpieczeństwa).
- Dotyczy więcej niż jednego komponentu albo zespołu.
- Ktoś rozważył i odrzucił rozsądną alternatywę.
Małe, lokalne, łatwo odwracalne wybory idą do opisu commita (`agent-commits`).

## Zasady
1. Jedna decyzja na rekord. Plik `docs/adr/NNNN-krotki-tytul.md`, numerowany po kolei.
2. Tytuł podaje decyzję krótkim wyrażeniem („Use PostgreSQL for event storage”).
3. Kontekst opisuje siły jako fakty: wymagania, ograniczenia, co się zmieniło. Neutralnie, bez sprzedawania.
4. Wypisz rozważane opcje, w tym „nic nie robić”, jeśli to realna opcja, z jedną linią plusów i minusów dla każdej.
5. Decyzja w jednym zdaniu zaczynającym się od „We will…” / „Zrobimy…”, a za nim główny powód.
6. Konsekwencje: pozytywne, negatywne i neutralne, łącznie z tym, co stanie się trudniejsze.
7. Status: Proposed, Accepted, Rejected, Deprecated albo Superseded by ADR-NNNN. **Agent wpisuje Proposed**; zatwierdza wyłącznie człowiek.
8. Nigdy nie przepisuj zaakceptowanego rekordu. Zmieniona decyzja dostaje nowy rekord, który zastępuje stary, a status starego wskazuje na nowy.
9. Zanim zaproponujesz zmianę w danym obszarze, przeczytaj jego rekordy i wymień te, którym zmiana by przeczyła.

## Szablon
```
# ADR-NNNN: <decyzja krótkim wyrażeniem>

Status: Proposed | Date: RRRR-MM-DD | Deciders: <osoby lub role>

## Context
<siły, ograniczenia, co się zmieniło — jako fakty>

## Considered options
1. <opcja> — plusy: … / minusy: …
2. <opcja> — plusy: … / minusy: …

## Decision
We will <decyzja>, because <główny powód>.

## Consequences
- Positive: …
- Negative: …
- Neutral / follow-ups: …
```

## Przykład
```
# ADR-0007: Skip calendar events without UID during sync

Status: Proposed | Date: 2026-12-13 | Deciders: repository owner; sync agent (author)

## Context
iCloud CalDAV zwraca wyjątki zdarzeń cyklicznych bez UID. Synchronizacja deduplikuje po UID.
Feedu iCloud nie da się zmienić.

## Considered options
1. Pomijać zdarzenia bez UID — plusy: deduplikacja działa poprawnie / minusy: te wyjątki się nie synchronizują.
2. Generować sztuczne UID z tytułu i daty — plusy: zdarzenia się pojawiają / minusy: kolizje przy zdarzeniach cyklicznych, duplikaty między uruchomieniami.

## Decision
We will skip events without UID and log them, because correct deduplication matters more than these rare exceptions.

## Consequences
- Positive: brak duplikatów między uruchomieniami.
- Negative: brakuje edytowanych pojedynczych wystąpień zdarzeń cyklicznych z iCloud.
- Follow-up: wrócić do tematu, jeśli iCloud zacznie zwracać UID (nowy ADR zastąpi ten).
```

## Ograniczenia
ADR pomaga tylko wtedy, gdy ktoś go czyta: wskaż `docs/adr/` w AGENTS.md lub CLAUDE.md (`agents-md`). Nie ma badań mierzących wpływ ADR na zachowanie agentów.

## Źródła
- https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- https://adr.github.io/madr/
- https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html
- https://cognition.com/blog/dont-build-multi-agents
