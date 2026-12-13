---
name: rfc2119-keywords
description: Porządkuje poziomy obowiązku w regułach dla agentów i specyfikacjach wg RFC 2119/8174 (MUST, MUST NOT, SHOULD, SHOULD NOT, MAY) w wersji umiarkowanej - MUST tylko dla twardych granic, zawsze z powodem, bez krzyczących wersalików. Użyj przy "MUST czy SHOULD", "co jest obowiązkowe, a co opcjonalne w regułach", "agent ignoruje regułę", "agent nadużywa narzędzia", "za dużo CRITICAL w prompcie". Nie używaj do stylu zdania (ste-writing-style) ani do zapisu wymagań funkcji (ears-requirements).
license: MIT
---

# Słowa wymagań RFC 2119/8174 dla agentów

RFC 2119 (1997) definiuje MUST / SHOULD / MAY w specyfikacjach IETF i w sekcji 6 zaleca używać ich oszczędnie, tylko tam, gdzie są naprawdę potrzebne. RFC 8174 (2017) dodaje, że specjalne znaczenie mają tylko słowa pisane wersalikami. GitHub Spec Kit używa tego w specach („FR-001: System MUST …”).

## Napięcie, które trzeba obsłużyć
Anthropic opisuje, że nowsze modele Claude silnie reagują na system prompt, a zapis „CRITICAL: You MUST use this tool” powoduje overtriggering. Zalecają „Use this tool when…” z podaniem powodu. Dlatego RFC stosujemy oszczędnie.

## Zasady
1. Zadeklaruj konwencję raz, na początku promptu.
2. MUST / MUST NOT tylko dla twardych granic: akcje nieodwracalne, bezpieczeństwo, dane osobowe, uprawnienia.
3. Każde MUST / MUST NOT ma uzasadnienie („…because this cannot be undone”). Model uogólnia z powodu.
4. SHOULD / SHOULD NOT dla zachowania domyślnego z dopuszczalnymi wyjątkami. Napisz, kiedy wolno odejść.
5. MAY dla jawnie dozwolonych opcji, których model mógłby się bać.
6. Resztę pisz zwykłym językiem, bez wersalików i bez CRITICAL/IMPORTANT/!!!.
7. [synteza] Kilka reguł MUST w jednym prompcie, nie kilkanaście. Długa lista twardych granic oznacza, że część z nich nie jest twarda.

## Procedura przeglądu istniejącego promptu
1. Wypisz wszystkie zdania nakazowe.
2. Sklasyfikuj każde: twarda granica / domyślne zachowanie / opcja / zbędne.
3. Twarde granice → MUST(NOT) + powód. Domyślne → SHOULD lub zwykłe zdanie. Zbędne → usuń.
4. Usuń krzykliwe wzmacniacze. Sprawdź, czy żadne MUST nie ma sprzecznego SHOULD.

## Snippet [synteza, nietestowane]
```
MUST, MUST NOT, SHOULD, SHOULD NOT and MAY have the RFC 2119/8174 meaning only when written in capitals.
MUST and MUST NOT mark hard limits; SHOULD marks defaults; MAY marks options. Everything else is normal guidance.
- You MUST NOT run destructive commands (rm -rf, DROP, force-push) without user confirmation,
  because these actions cannot be undone.
- You SHOULD run the test suite before you report completion, so the user gets verified work.
- You MAY create scratch files under /tmp.
```

## Ograniczenia
Brak badań, że RFC 2119 w promptach poprawia posłuszeństwo modelu; przegląd z 2026 r. znalazł tylko blogi. To konwencja porządkująca dla autora.

## Źródła
- https://www.rfc-editor.org/rfc/rfc2119
- https://www.rfc-editor.org/rfc/rfc8174
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md
