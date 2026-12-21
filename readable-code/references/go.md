# Go

## Standards
- Effective Go: https://go.dev/doc/effective_go
- Go Code Review Comments: https://go.dev/wiki/CodeReviewComments
- Google Go Style Guide: https://google.github.io/styleguide/go/

## What check.py runs
`gofmt -e`, `gofmt -l`, `go vet`; in a module also `golangci-lint` when installed.
Limits it checks: the `funlen`, `nestif` and `gocyclo` defaults or the project's settings (`funlen`: 60 lines, 40 statements); not locals.

## Rules that matter in review
- gofmt decides the layout.
- Never discard an error with `_`. Add context: `fmt.Errorf("read config: %w", err)`.
- Handle the error first; keep the normal path at the lowest indentation.
- `context.Context` is the first parameter.
- It must be clear when each goroutine ends.
- Define an interface where it is used, when a second implementation or a test needs it.

## Typical slips in generated code [synthesis]
- Interfaces with one implementation, copied from a Java habit.
- Goroutines with no way to stop.
- `panic` for ordinary errors.
