---
name: icd203-uncertainty
description: Wyraża niepewność w ocenach i prognozach wg standardów wywiadu ICD 203 i UK PHIA - stała skala słów z przedziałami procentowymi, osobno prawdopodobieństwo i osobno pewność wyliczona z ocen źródeł, etykiety FAKT/ZAŁOŻENIE/OCENA. Ma tryb wykonawczy i projektowy. Użyj przy "jak bardzo to pewne", "oceń prawdopodobieństwo", "prognoza z oceną pewności", "skalibruj język niepewności", "raport analityczny z niepewnością". Nie używaj do oceny samych źródeł (admiralty-source-grading) ani do całego researchu (chain-research).
license: MIT
---

# Niepewność: ICD 203 + PHIA

Sherman Kent (CIA, 1951): „serious possibility” znaczyło dla autora szacunku ~65%, a dla współpodpisujących od 20% do 80%. Dzisiejsze standardy mają wspólny rdzeń:
- **stały słownik prawdopodobieństwa** z przedziałami liczbowymi (ICD 203),
- **osobną oś pewności** = jakość materiału dowodowego. Poziomy High / Moderate / Low pochodzą z UK PHIA i praktyki analitycznej, nie z samej ICD 203.

ICD 203 zakazuje łączenia pewności i prawdopodobieństwa w jednym zdaniu. PHIA wymaga przy niskiej pewności opisu, co by ją podniosło.

## Skala (ICD 203)
| Termin | Przedział |
|---|---|
| almost no chance / prawie wykluczone | 1–5% |
| very unlikely / bardzo mało prawdopodobne | 5–20% |
| unlikely / mało prawdopodobne | 20–45% |
| roughly even chance / mniej więcej po równo | 45–55% |
| likely / prawdopodobne | 55–80% |
| very likely / bardzo prawdopodobne | 80–95% |
| almost certain / prawie pewne | 95–99% |

Nigdy 0% ani 100%. Wartość na granicy przedziałów przypisz do przedziału bliższego 50% [synteza]. „Likely” znaczy w IPCC ≥66%, w PHIA 55–75% - w jednym dokumencie tylko jedna zadeklarowana skala.

## Progi pewności [synteza, nietestowane]
Najpierw oceń źródła (`admiralty-source-grading`), potem wyznacz pewność:
- **High**: co najmniej dwa niezależne źródła A–B z oceną informacji 1–2 i brak nierozstrzygniętych sprzeczności.
- **Moderate**: jedno źródło A–B z oceną 1–2 albo kilka źródeł C, spójnych ze sobą.
- **Low**: tylko źródła C–F, jedno źródło bez potwierdzenia albo nierozstrzygnięta sprzeczność.

## Tryb wykonawczy - zasady
1. Słowo zawsze z przedziałem w nawiasie. Zapis podwójny poprawia zgodność interpretacji u ludzi (Budescu 2012).
2. Bez „może”, „mogłoby”, „possibly” w miejsce oceny.
3. Pewność osobnym zdaniem, według progów powyżej.
4. Przy Low: „Co podniosłoby pewność: …”.
5. „Nie da się ocenić” to dopuszczalna odpowiedź.
6. Każde istotne zdanie oznacz: FACT (ze źródłem) / ASSUMPTION / JUDGMENT.
7. Rozważ co najmniej jedną hipotezę alternatywną i powiedz, dlaczego jest słabsza.

## Tryb projektowy - snippet
```
For judgments about uncertain things, use only these terms, always with the band:
almost no chance (1–5%) | very unlikely (5–20%) | unlikely (20–45%) | roughly even chance (45–55%) |
likely (55–80%) | very likely (80–95%) | almost certain (95–99%).
Do not use "may", "might" or "could" in place of a judgment.
State confidence in a separate sentence: High / Moderate / Low, derived only from the evidence:
High = 2+ independent A–B sources rated 1–2 and no open conflict; Low = only C–F sources, a single unconfirmed source, or an open conflict; otherwise Moderate.
Never mix likelihood and confidence in one sentence. For Low confidence, add: "What would raise confidence: ...".
"Cannot assess" is an acceptable answer. Label each statement as FACT (cited), ASSUMPTION or JUDGMENT.
```

## Uczciwie o dowodach
- Stała skala daje **spójność komunikatu, a nie kalibrację**. Badanie z 2026 r. (9 modeli, deskryptory Spiegelhaltera z mapowaniem IPCC, czyli inna skala niż tu): spójność wysoka, kalibracja słaba, zawyżanie prawdopodobieństwa; bez grupy kontrolnej.
- GPT-4 rozchodzi się z ludźmi w 12 z 17 wyrażeń; deklarowana pewność modeli skupia się w 80–100%.
- Kalibrację bierz z liczenia dowodów, próbkowania i weryfikatorów, nie z „czucia” modelu.

## Źródła
- https://archive.dni.gov/files/documents/ICD/ICD-203.pdf
- https://www.gov.uk/government/publications/explaining-uncertainty-in-uk-intelligence-assessment/explaining-uncertainty-in-uk-intelligence-assessment
- https://www.cia.gov/resources/csi/static/Words-of-Estimative-Probability.pdf
- https://dx.doi.org/10.1007/s10584-011-0330-3
- https://arxiv.org/pdf/2607.03882
- https://arxiv.org/html/2405.15185v1
