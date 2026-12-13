---
name: agent-postmortem
description: Pisze bezwinny (blameless) postmortem awarii agenta AI lub automatyzacji wg układu Google SRE - wpływ, trigger, przyczyny systemowe, wykrycie, oś czasu na poziomie wywołań narzędzi, działania z właścicielem. Użyj przy "agent coś zepsuł", "analiza incydentu agenta", "postmortem", "co poszło nie tak z automatyzacją", "RCA", "dlaczego agent to zrobił". Nie używaj do bieżącego raportu z zadania (bluf-report) ani do prośby o decyzję w trakcie awarii (sbar-escalation).
license: MIT
---

# Blameless postmortem dla agenta

Google SRE: postmortem opisuje system, nie winnych. Dla agenta oznacza to zakaz przyczyny „model był głupi” - szukasz, co w prompcie, narzędziach, uprawnieniach, danych i bramkach pozwoliło na błąd. Układ sekcji wzorowany na przykładowym postmortemie z książki Google SRE (CC BY-NC-ND 4.0).

## Szablon
```
# Postmortem: <krótki opis> — <data>
Status: draft / reviewed | Autor: ... | Waga: ...

## Summary
<2–3 zdania: co się stało, wpływ, czy naprawione>
## Impact
Co było błędne lub utracone, kogo dotknęło, jak długo, koszt (tokeny, pieniądze, dane).
## Trigger
Konkretne zdarzenie, które uruchomiło awarię (wiadomość, dane wejściowe, zmiana promptu lub modelu).
## Root causes and contributing factors
- Prompt / instrukcje: ...
- Narzędzia i ich opisy: ...
- Uprawnienia / brak bramki: ...
- Dane i kontekst (np. treść z prompt injection, nieaktualny dokument): ...
- Brak weryfikacji / evalu: ...
## Detection
Kto lub co wykryło, po jakim czasie, czy alert zadziałał.
## Resolution
Co zrobiono, żeby przywrócić stan.
## Timeline (tool-call level)
| czas | krok | wywołanie / decyzja agenta | wynik |
## Action items
| działanie | typ (prevent / detect / mitigate) | właściciel | termin |
## Lessons learned
What went well | What went wrong | Where we got lucky
```

## Zasady
1. Oś czasu buduj z logów wywołań narzędzi, nie z pamięci ani z podsumowania agenta.
2. Przyczyny wielokrotne, bez jednej „root cause” na siłę.
3. Każda przyczyna → co najmniej jedno działanie. Preferuj zmiany strukturalne (bramka, uprawnienie, eval) nad „dopiszemy zdanie w prompcie”. [synteza] W studium przypadku ChatDev (MAST) zmiana ról i przepływu dała tylko +9,4%; to jeden system, ale kierunek jest wyraźny.
4. Dodaj scenariusz Gherkin odtwarzający awarię do zestawu evali (skill `gherkin-evals`).
5. Pole „where we got lucky” jest obowiązkowe - pokazuje bliskie zdarzenia.
6. Przed udostępnieniem usuń z osi czasu i cytatów sekrety, tokeny i dane osobowe (zastąp `[REDACTED]`).

## Ograniczenia
Bez logów na poziomie wywołań narzędzi postmortem będzie zgadywaniem. Jeśli ich nie ma, pierwszym działaniem jest ich włączenie.

## Źródła
- https://sre.google/sre-book/example-postmortem/
- https://arxiv.org/html/2503.13657v3
