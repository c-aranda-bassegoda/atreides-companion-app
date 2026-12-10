# Project guidance

- Read [README.md](README.md) for setup and project checks.
- Consult [docs/glossary.md](docs/glossary.md) for Dune 2019 base-game terminology.
- Consult relevant files under `docs/` when they exist and the OpenSpec artifacts under `openspec/` for the current design and requirements.
- Run the repository's lint, type and test checks when relevant to your changes.
- Tests must verify current, supported behavior against its requirements. Do not use snapshots to test configuration, write tests solely to assert that removed functionality is absent, or compare behavior with the former implementation. Cover meaningful inputs, outcomes, and error cases of functionality that remains supported.

- Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) for commit messages.
