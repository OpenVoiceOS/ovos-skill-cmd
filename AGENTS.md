# Agent notes: ovos-skill-cmd

An OpenVoiceOS skill that runs the shell commands named in its `alias` setting. The skill id is `ovos-skill-cmd.openvoiceos`.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_skill_cmd/__init__.py` | `CmdSkill`: the two intent handlers and the command launch. |
| `ovos_skill_cmd/locale/<lang>/` | Intents, dialogs and the `script` entity. Most locales also have `skill.json`. |
| `ovos_skill_cmd/version.py` | The version. The release workflows write it. Do not edit it. |
| `pyproject.toml` | Dependencies, the `opm.skill` entry point and the pytest options. |
| `test/unittests/` | Plugin discovery and skill loading. |
| `test/end2end/` | Intent routing with ovoscope, and the golden and negative utterance files. |
| `docs/` | User pages. `docs/check_examples.py` compares their tables with the code. |

## Setup

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
```

## Tests and lint

| Command | Workflow |
| :--- | :--- |
| `.venv/bin/pytest test/unittests -v` | `.github/workflows/build-tests.yml`, `coverage.yml` |
| `.venv/bin/python -m pytest test/end2end/ -v` | `.github/workflows/ovoscope.yml` |
| `ruff check .` | `.github/workflows/lint.yml` |
| `python3 docs/check_examples.py` | no workflow. Run it after a change to the code or the docs. |

The workflows call shared workflows from `OpenVoiceOS/gh-automations`. `locale_check.yml` checks that the package build includes the locale folders. `skill-check.yml` runs `ovos-spec-lint` on the locale files.

## Rules that tests enforce

- Each locale that has `.intent` files has a `test/end2end/golden_utterances_<lang>.jsonl` file, and each such file has a locale.
- Each locale has every `.intent` file of `en-US`.
- The negative utterance files include `en-US`, and no language without golden rows.
- `pyproject.toml` sets `ovoscope_min_routing_rate` to 0.8.
