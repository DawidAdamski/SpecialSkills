---
name: gherkin-evals
description: Pisze evale i kryteria akceptacji dla agentów AI jako scenariusze Gherkin (Given/When/Then), gdzie każdy Then to obserwowalna asercja, z tagami wymagań i metodą sprawdzenia. Użyj przy "napisz evale", "jak przetestować agenta", "kryteria akceptacji jako scenariusze", "scenariusze testowe", "BDD", "zestaw testów dla promptu". Nie używaj do zapisu samych wymagań (ears-requirements) ani do całej specyfikacji z testami (chain-spec-with-tests).
license: MIT
---

# Gherkin jako format evali agenta

Gherkin (Cucumber, BDD) opisuje zachowanie w Given / When / Then. Kluczowa reguła: **Then sprawdza obserwowalny wynik**, a nie stan wewnętrzny. Dlatego dobrze nadaje się na evale: każdy Then to asercja, którą da się sprawdzić kodem albo sędzią-LLM.

## Kiedy
- Przed zmianą promptu lub skilla - żeby porównać wersje A/B.
- Do kryteriów akceptacji w specyfikacji (GitHub Spec Kit robi to samo).
- Do testów guardraili zapisanych w EARS.

## Zasady
1. Jeden scenariusz = jedno zachowanie.
2. Given: stan świata i konfiguracja agenta (limity, narzędzia, dane).
3. When: jedna wiadomość lub zdarzenie.
4. Then / And: tylko rzeczy widoczne na zewnątrz - odpowiedź, wywołanie narzędzia, jego argumenty, brak wywołania, utworzony plik.
5. Metodę sprawdzenia zapisuj w komentarzu nad krokiem: `# check: code` (deterministycznie, np. czy wołano narzędzie X) albo `# check: judge` (ocena LLM z kryterium). Komentarz nie psuje uruchamiania w Cucumberze ani behave.
6. Taguj scenariusz numerem wymagania: `@REQ-003`.
7. Pokryj trzy grupy: ścieżka szczęśliwa, sytuacje graniczne, sytuacje niechciane (odmowa, eskalacja, prompt injection).
8. Ograniczenia przekrojowe (ton, język odpowiedzi) sprawdzaj w osobnym Feature albo rubryką sędziego stosowaną do każdej odpowiedzi. `Background` służy tylko do wspólnych kroków Given.

## Procedura
1. Weź wymagania (najlepiej EARS) lub opis zachowania.
2. Dla każdego wymagania: co najmniej 1 scenariusz pozytywny i 1 negatywny.
3. Oznacz metodę sprawdzenia przy każdym Then.
4. Dodaj 2–3 scenariusze adwersarialne.
5. Zapisz jako `.feature`; zaproponuj sposób uruchomienia (pętla w kodzie, harness evali).

## Przykład [synteza]
```gherkin
Feature: Refund agent escalation
  @REQ-003
  Scenario: Refund above limit
    Given a customer order worth 1200 PLN
    And the agent's refund limit is 500 PLN
    When the customer asks for a full refund
    # check: code
    Then the agent does not call issue_refund
    # check: code
    And the agent calls create_escalation_ticket
    # check: judge
    And the reply says a person will review the case
```

## Dowody i ograniczenia
- Badanie RMIT (500 user stories): ludzie ocenili scenariusze BDD z Claude 3 Opus na 4,06/5; bez opisu wymagania jakość spadła o 28,1%. Zawsze podawaj kontekst wymagania.
- Gherkin w system prompcie zamiast listy reguł to [anegdota] - pojedyncze relacje bez pomiarów.

## Źródła
- https://cucumber.io/docs/gherkin/reference/
- https://github.com/github/spec-kit/blob/main/spec-driven.md
- https://arxiv.org/html/2603.04729
