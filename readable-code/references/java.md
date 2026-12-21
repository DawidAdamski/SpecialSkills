# Java

## Standards
- Google Java Style Guide: https://google.github.io/styleguide/javaguide.html
- SEI CERT Java: https://cmu-sei.github.io/secure-coding-standards/

## What check.py runs
`javac -Xlint:all`; `google-java-format` and `checkstyle` when installed. Projects with dependencies need `--classpath`, or use the Maven or Gradle build.
Limits it checks: only what the checkstyle configuration asks for; the default Google one has no function length limit.

## Rules that matter in review
- Braces on every `if`, `for` and `while`.
- Never ignore a caught exception without a comment that says why.
- `@Override` on every override.
- `try`-with-resources for anything closable.
- Records for plain data; immutable by default.

## Typical slips in generated code [synthesis]
- Factory, builder and interface for one class.
- Getters and setters where a record is enough.
- `catch (Exception e) { e.printStackTrace(); }`
