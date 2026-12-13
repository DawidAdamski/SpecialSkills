---
name: agents-md
description: Pisze lub przycina AGENTS.md / CLAUDE.md dla repozytorium wg wyników badań - tylko nieoczywiste konwencje, komendy, wymagania niefunkcjonalne i znane pułapki, zebrane od człowieka i z historii, nie z samego skanu repo. Użyj przy "napisz AGENTS.md", "napisz CLAUDE.md", "plik instrukcji dla agenta w repo", "agent nie zna konwencji projektu", "odchudź CLAUDE.md". Nie używaj do notatek wiedzy (rag-ready-notes) ani do skilli (skill-authoring).
license: MIT
---

# AGENTS.md / CLAUDE.md - tylko to, czego agent nie odgadnie

AGENTS.md (Agentic AI Foundation / Linux Foundation, 60 tys.+ projektów) to README dla agentów, Markdown bez wymaganych pól; obowiązuje najbliższy plik w drzewie katalogów. Claude Code czyta CLAUDE.md - jeśli używasz obu, jeden niech odsyła do drugiego.

## Co mówią dane
- **ETH Zurich (arXiv 2602.11988)**: pliki kontekstu generowane przez LLM nie poprawiły skuteczności agentów, a podniosły koszt o ~20–23%. Pliki pisane przez ludzi dały niewielki, nieistotny statystycznie zysk. Przeglądy repozytorium nie pomagały agentom szybciej znaleźć plików. Rekomendacja autorów: tylko nieoczywiste konwencje i wymagania niefunkcjonalne. Szczegółowe liczby (−0,5% do −2%, +2,4%) pochodzą z notatek badawczych, nie z abstraktu - sprawdź w tabelach pracy przed cytowaniem.
- **„Agent READMEs” (2303 pliki)**: trudne w czytaniu (mediana Flesch 16,6 dla CLAUDE.md); bezpieczeństwo porusza tylko 14,5%.

## Skąd brać treść (to jest sedno skilla)
Badanie mówi, że plik napisany przez model ze skanu repo nie pomaga. Dlatego:
1. **Zapytaj człowieka** o konwencje odbiegające od domyślnych, o zakazy („nie dotykaj …”) i o wymagania niefunkcjonalne.
2. **Weź pułapki z historii**: postmortemy, rewerty, komentarze w code review, powtarzające się poprawki agentów.
3. **Komendy sprawdź przez uruchomienie** (test jednego pliku, całość, lint). Nie wpisuj komendy, która nie zadziałała.
4. **Niczego nie dopisuj z samego skanu repo.** Jeśli coś da się odczytać z kodu lub standardu języka, agent też to odczyta.

## Co wpisać
- Komendy: build, test (jeden plik / całość), lint, uruchomienie lokalne.
- Konwencje odbiegające od domyślnych.
- Wymagania niefunkcjonalne: bezpieczeństwo, wydajność, zgodność, czego nie dotykać.
- Pułapki z historii.
- Zasady pracy: commity (skill `agent-commits`), PR zamiast pusha, kiedy pytać.

## Czego nie wpisywać
Opisu architektury i listy katalogów, rzeczy oczywistych z kodu, ogólników („pisz czysty kod”), sekretów i danych środowiskowych.

## Szablon
```
# AGENTS.md
## Commands
- Test one file: `...` | All tests: `...` | Lint: `...`
## Conventions (non-obvious only)
## Do not touch
- `<path>` — <reason>
## Security & non-functional
## Known pitfalls
```

## Procedura przycinania istniejącego pliku
1. Każdą linię oceń testem „czy agent zrobiłby źle bez niej?”. Nie → usuń.
2. Opis architektury → usuń albo zostaw jedno zdanie.
3. Dodaj brakujące: komendy testów, bezpieczeństwo, pułapki.

## Ograniczenia
Ten skill każe modelowi pisać plik, a cytowane badanie mówi, że pliki pisane przez model nie pomagają. Rozwiązaniem jest procedura zbierania treści od człowieka i z historii - bez niej skill robi to, co badanie odradza. Mierz efekt na swoim repo: porównaj zadania z plikiem i bez.

## Źródła
- https://agents.md/
- https://arxiv.org/html/2602.11988
- https://arxiv.org/html/2511.12884v1
