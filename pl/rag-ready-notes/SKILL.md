---
name: rag-ready-notes
description: Pisze lub przerabia notatki i dokumentację tak, żeby dobrze działały w RAG i dla agentów - Information Mapping i Diátaxis (jeden typ na notatkę, etykieta, samodzielne fragmenty) wsparte techniką Contextual Retrieval. Użyj przy "notatka pod RAG", "przygotuj dokumentację dla agenta", "jak pisać notatki, żeby AI je znajdowało", "przepisz dokumentację na samodzielne fragmenty", "Diátaxis", "chunking notatek". Nie używaj do plików instrukcji repozytorium (agents-md) ani do skilli (skill-authoring).
license: MIT
---

# Notatka pod RAG

Klasyczne standardy dokumentacji powtarzają jedną zasadę: **jednostka zrozumiała w oderwaniu od reszty**. Tego potrzebuje fragment w RAG.
- **Information Mapping** (Robert Horn): małe jednostki, jeden temat na jednostkę, wyraźna etykieta, spójne terminy, „dostępny szczegół”.
- **Diátaxis** (Daniele Procida): tutorial / how-to / reference / explanation. Podobny podział typów ma DITA (concept / task / reference).
- **Anthropic Contextual Retrieval**: fragment bez kontekstu („przychody wzrosły o 3%”) przepada w wyszukiwaniu. Dodanie do każdego fragmentu 50–100 tokenów kontekstu zmniejszyło odsetek nieudanych wyszukiwań z 5,7% do 3,7%, a w pełnym potoku z BM25 i rerankingiem do 1,9% (−67%).

## Zasady
1. Jeden typ na notatkę: explanation (concept), how-to (task), reference, tutorial - oraz **decision** (rekord decyzji; dodatek autora, nie ma go w Diátaxis ani DITA; decyzje architektoniczne w repo zapisuj skillem `decision-record`). Nie mieszaj instrukcji z wyjaśnieniem.
2. Tytuł nazywa temat („Backup NAS na B2 – procedura”), nie „Notatki 3”.
3. Na górze 1–2 zdania streszczenia, zrozumiałe bez innych notatek: nazwa systemu, okres, właściciel.
4. Jeden nagłówek H2 = jeden podtemat. [synteza] Granice wyznaczone przez autora wyglądają na dobre miejsca cięcia: w porównaniu 36 strategii algorytmicznych najlepiej wypadło grupowanie akapitów (nDCG@5 0,459), najgorzej cięcie po stałej liczbie znaków (0,244). Badanie nie testowało nagłówków. Sprawdź, czy Twój chunker tnie po nagłówkach - jeśli nie, ta reguła nic nie da w wyszukiwaniu.
5. Powtarzaj nazwy bytów zamiast „to”, „jak wyżej”, „ten serwer”.
6. Linkuj powiązane notatki, ale nie bądź od nich zależny w rozumieniu.
7. Jeden termin na jedno pojęcie w całej bazie (skill `ste-writing-style`).
8. Długie szczegóły do osobnej notatki reference, z linkiem („dostępny szczegół”).

## Szablon
```
# <Tytuł, który nazywa temat>
type: explanation | how-to | reference | tutorial | decision
Summary: <1–2 zdania, sensowne bez kontekstu; nazwij system, okres, właściciela>

## <Podtemat 1>        ← granica fragmentu
...
## <Podtemat 2>
...
Related: [[...]]
```
How-to: `## Wymagania wstępne` → `## Kroki` (numerowane, jeden krok = jedna czynność) → `## Wynik / jak sprawdzić`.
Decision: `## Kontekst` → `## Decyzja` → `## Odrzucone opcje` → `## Konsekwencje`.

## Procedura przeróbki istniejącej notatki
1. Ustal typ. Jeśli są dwa - podziel na dwie notatki.
2. Popraw tytuł i dopisz streszczenie.
3. Podziel na H2 po podtematach.
4. Usuń odwołania zależne od kontekstu, powtórz nazwy.
5. Wydziel długie szczegóły.

## Ograniczenia
- Brak badania „ta sama wiedza, inna struktura” w RAG. Hasła o „AI-ready DITA/Diátaxis” to głównie marketing i anegdoty.
- Vectara: chunking semantyczny nie daje stałego zysku; wybór modelu embeddingów waży więcej.
- Baza poniżej ~200 tys. tokenów: Anthropic radzi wczytać całość do promptu zamiast RAG. Wtedy struktura pomaga w nawigacji, nie w embeddingach.

## Źródła
- https://www.anthropic.com/engineering/contextual-retrieval
- https://diataxis.fr/
- https://medium.com/@precisioncontent/information-mapping-principles-explained-4cdefe9cdaf0
- https://arxiv.org/html/2603.06976
- https://www.arxiv.org/pdf/2410.13070
