---
name: skill-authoring
description: Projektuje i przegląda Agent Skills (SKILL.md) wg specyfikacji i zasady stopniowego ujawniania - opis wyzwalający z frazami "użyj przy" i "nie używaj do", treść poniżej 500 linii, szczegóły w references/ jeden poziom w głąb, test wyzwalania. Użyj przy "napisz skill", "zrób skilla z tego", "SKILL.md", "skill się nie odpala", "skill jest za długi", "przejrzyj moje skille". Nie używaj do plików instrukcji repozytorium (agents-md).
license: MIT
---

# Pisanie skilli: stopniowe ujawnianie

Agent Skills (Anthropic, październik 2025; otwarty standard od grudnia 2025) działają w trzech warstwach:
1. **Metadane** (`name`, `description`, ~100 tokenów) - stale w kontekście, decydują o odpaleniu.
2. **Treść SKILL.md** - wczytywana, gdy skill jest potrzebny; poniżej ~5000 tokenów i 500 linii.
3. **Pliki w `references/`, `scripts/`, `assets/`** - wczytywane na żądanie, odwołania najwyżej jeden poziom w głąb.

To „dostępny szczegół” z Information Mapping przeniesiony na okno kontekstu [synteza].

## Zasady - frontmatter
1. `name`: małe litery, cyfry i myślniki, ≤ 64 znaki, bez podwójnych myślników i bez myślnika na początku lub końcu, **równy nazwie katalogu**.
2. `description` (≤ 1024 znaki) mówi **co robi, kiedy użyć i kiedy nie używać**. Wpisz frazy, którymi użytkownik naprawdę prosi, w jego języku, oraz „Nie używaj do … (użyj X)”.
3. Opis nie obiecuje więcej, niż skill robi, i nie dubluje fraz innych skilli.
4. Opcjonalnie: `license`, `compatibility` (wymagania środowiska), `metadata`.

## Zasady - treść
1. Na górze 1–3 zdania: czym jest metoda i dlaczego działa.
2. Sekcje według potrzeby: zasady, procedura, szablon lub przykład, ograniczenia, źródła.
3. Zasady numerowane, sprawdzalne, krótkimi zdaniami (`ste-writing-style`).
4. Twarde granice z powodem, bez krzyczących wersalików (`rfc2119-keywords`).
5. Jeden szablon i jeden konkretny przykład lepsze niż pięć wariantów. Agent uczy się z przykładu bardziej niż z zastrzeżenia - przykład nie może przeczyć regułom.
6. Długie tabele i katalogi → `references/<temat>.md`, z jednym zdaniem w SKILL.md, kiedy je czytać.
7. Kroki deterministyczne (walidacja, konwersja) → skrypt w `scripts/`.
8. Oznacz, co jest dowiedzione, a co jest syntezą.
9. Odwołuj się do innych skilli po nazwie i dopisz sekcję „Wymaga skilli”, jeśli bez nich skill nie działa.
10. Skill behawioralny (coś, co agent ma robić sam w chwili działania) potrzebuje trybu projektowego: snippetu do wklejenia w system prompt, bo w chwili działania nikt nie wypowie frazy wyzwalającej.

## Procedura przeglądu skilla
1. Czy `description` ma realne frazy, „kiedy” i „nie używaj do”? Czy nie dubluje innego skilla?
2. Czy `name` = nazwa katalogu? Uruchom `skills-ref validate <katalog>`, jeśli narzędzie jest dostępne.
3. Policz linie. > 500 → wydziel szczegóły do `references/`.
4. Czy każda zasada jest sprawdzalna? Czy przykład zgadza się z zasadami?
5. Test wyzwalania: 3–5 próśb, które powinny odpalić skill, i 2–3, które nie powinny (`gherkin-evals`). Zapisz wyniki.

## Szablon
```
---
name: <czynnosc-kebab-case>
description: <Co robi>. Użyj przy "<fraza 1>", "<fraza 2>". Nie używaj do <X> (<inny-skill>).
license: MIT
---
# <Nazwa>
<1–3 zdania: co to i dlaczego działa>
## Zasady
## Procedura
## Szablon / Przykład
## Ograniczenia
## Źródła
```

## Ograniczenia
Brak niezależnej ewaluacji skuteczności Skills. Jakość zależy głównie od opisu wyzwalającego - testuj go.

## Źródła
- https://agentskills.io/specification
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
