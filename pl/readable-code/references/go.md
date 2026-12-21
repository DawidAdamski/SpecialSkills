# Go

## Standardy
- Effective Go: https://go.dev/doc/effective_go
- Go Code Review Comments: https://go.dev/wiki/CodeReviewComments
- Google Go Style Guide: https://google.github.io/styleguide/go/

## Co uruchamia check.py
`gofmt -e`, `gofmt -l`, `go vet`; w module także `golangci-lint`, jeśli jest.
Sprawdzane limity: domyślne `funlen`, `nestif`, `gocyclo` albo ustawienia projektu (`funlen`: 60 linii, 40 instrukcji); zmiennych lokalnych nie.

## Zasady ważne przy review
- O układzie decyduje gofmt.
- Nie wyrzucaj błędu przez `_`. Dodaj kontekst: `fmt.Errorf("read config: %w", err)`.
- Najpierw obsłuż błąd; normalna ścieżka na najmniejszym wcięciu.
- `context.Context` jako pierwszy parametr.
- Musi być jasne, kiedy kończy się każda goroutine.
- Interfejs definiuj tam, gdzie jest używany, gdy potrzebuje go druga implementacja albo test.

## Typowe potknięcia w generowanym kodzie [synteza]
- Interfejsy z jedną implementacją, z nawyku z Javy.
- Goroutines bez sposobu zatrzymania.
- `panic` przy zwykłych błędach.
