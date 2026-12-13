---
name: agent-commits
description: Pisze commity i changelog wg Conventional Commits 1.0.0 i Keep a Changelog 1.1.0, z mapowaniem na SemVer i trailerami uzasadnienia w stylu Lore (Constraint, Rejected, Tested/Not-tested), żeby następna sesja agenta wiedziała "dlaczego". Użyj przy "napisz commit", "commit message", "changelog", "release notes", "jaka wersja po tych zmianach". Nie używaj do opisu awarii (agent-postmortem).
license: MIT
---

# Commity i changelog dla agentów

- **Conventional Commits 1.0.0**: `type(scope)!: description`, opcjonalne body i footer. Specyfikacja wymaga typów `feat` i `fix`; inne (docs, refactor, test, chore, perf, ci, build) to konwencja. `!` albo footer `BREAKING CHANGE:` = zmiana łamiąca.
- **SemVer**: `fix` → PATCH, `feat` → MINOR, zmiana łamiąca → MAJOR.
- **Keep a Changelog 1.1.0**: changelog dla ludzi, najnowsza wersja na górze, sekcja `[Unreleased]`, grupy Added / Changed / Deprecated / Removed / Fixed / Security, daty ISO.
- **Lore** (propozycja, arXiv 2026): trailery git z uzasadnieniem, bo agentom w kolejnej sesji brakuje głównie „dlaczego”. Bez wyników ewaluacji.

## Zasady - commit
1. Nagłówek do ~72 znaków, tryb rozkazujący, bez kropki (konwencja gita, nie wymóg CC): `fix(auth): retry token refresh once on 401`.
2. Jeden commit = jedna zmiana logiczna. Nie mieszaj refaktoru z poprawką.
3. Body: co i dlaczego, nie jak (jak widać w diffie).
4. Trailery uzasadnienia, gdy decyzja nie jest oczywista:
   - `Constraint:` ograniczenie, które wymusiło rozwiązanie
   - `Rejected:` odrzucona alternatywa i powód
   - `Tested:` / `Not-tested:` co sprawdzono, czego nie
   - `Directive:` wskazówka dla przyszłych zmian w tym miejscu
5. Nie wymyślaj testów. Jeśli nie uruchomiono - `Not-tested:`.
6. Bez sekretów, danych osobowych i wklejonych logów z tokenami.
7. Nie commituj i nie pushuj bez prośby zlecającego. Napisz wiadomość i pokaż ją.

## Przykład
```
fix(sync): skip iCloud events without UID

iCloud CalDAV returns recurring exceptions without UID; the sync
crashed on dict lookup and stopped the whole run.

Constraint: cannot change the iCloud feed
Rejected: generating synthetic UIDs — breaks dedup across runs
Tested: unit test for missing UID, manual run on one calendar
Not-tested: shared calendars
```

## Zasady - changelog
1. Wpisy dla użytkownika, nie lista commitów.
2. Nowe zmiany do `[Unreleased]`; przy wydaniu → `## [1.4.0] - 2026-12-13`.
3. `Security` zawsze osobno i jasno.

## Ograniczenia
Conventional Commits nie mówi „dlaczego” - stąd trailery. Lore to propozycja bez pomiarów; traktuj trailery jako dobrą praktykę, nie dowiedziony standard.

## Źródła
- https://www.conventionalcommits.org/en/v1.0.0/
- https://keepachangelog.com/en/1.1.0/
- https://semver.org/
- https://arxiv.org/pdf/2603.15566
