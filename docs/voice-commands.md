# Voice commands
<!-- agent-hint
covers: intents, slot matching, answers, supported languages
source: ovos_skill_cmd/__init__.py, ovos_skill_cmd/locale/
generated: no
verify: python3 docs/check_examples.py
see: settings.md
-->

This page tells you what to say to the skill and what it answers.

## Intents

| Intent file | What the skill does |
| :--- | :--- |
| `run_script_command.intent` | Runs the command of the alias that you say. |
| `list_scripts.intent` | Says the names of all aliases. |

The `en-US` sentences are these. A `|` separates the alternatives in the parentheses.

```text
(run|execute|launch) (command|script) {script}

(list|what are) my (aliases|scripts|commands)
what (scripts|commands) (do you know|are configured)
which (scripts|commands) can you run
```

## How the skill finds an alias

The text in the `{script}` slot must be equal to a key of `alias`. A difference in a letter, a space or a capital letter gives the `unknown_script` answer, and no command runs.

The skill adds your alias names to the `script` entity when it loads. It does this for the configured language and for each secondary language.

## Answers

| Dialog | When the skill says it |
| :--- | :--- |
| `running.dialog` | The alias exists. The skill says this before it starts the command. |
| `unknown_script.dialog` | The alias does not exist. |
| `no_scripts.dialog` | You ask for the list, and `alias` is empty. |

No setting turns off the `running` answer ([issue 38](https://github.com/OpenVoiceOS/ovos-skill-cmd/issues/38)).

The list answer is not from a dialog file. With two or more aliases, the skill puts the English word "and" before the last name in every language ([issue #123](https://github.com/OpenVoiceOS/ovos-skill-cmd/issues/123)).

## Languages

Each row shows one sentence to run the alias `backup` and one sentence to get the list.

| Language | Run an alias | Get the list |
| :--- | :--- | :--- |
| `pt-PT` | "executa o script backup" | "lista os meus scripts" |
| `pt-BR` | "execute script backup" | "liste meus scripts" |
| `es-CO` | "ejecuta el script backup" | "lista mis scripts" |
| `fr-FR` | "lance le script backup" | "liste mes scripts" |
| `it-IT` | "esegui lo script backup" | "elenca i miei script" |
| `de-DE` | "starte das skript backup" | "zeige meine skripte" |
| `nl-NL` | "start script backup" | "toon mijn scripts" |
| `da-DK` | "kør script backup" | "vis mine scripts" |
| `kab` | "selkem askript backup" | "sken-iyi-d iskripten-iw" |
| `hi-IN` | not supported | not supported |
| `bn-IN` | not supported | not supported |
| `mwr` | not supported | not supported |
| `ca-ES` | "executa l'ordre backup" | "llista els meus scripts" |
| `en-US` | "run script backup" | "list my scripts" |
| `es-ES` | "ejecuta el script backup" | "lista mis scripts" |
| `eu-ES` | "exekutatu komandoa backup" | "zerrendatu nire scriptak" |
| `fa-IR` | "اجرای اسکریپت backup" | "لیست اسکریپت های من" |
| `gl-ES` | "executa o script backup" | "lista os meus scripts" |
| `oc-FR` | "executa l'script backup" | "lista las miás scripts" |
| `pl-PL` | "uruchom polecenie backup" | "lista moich skryptów" |
| `ru-RU` | "Запустить сценарий backup" | "Перечислите мои сценарии" |
| `sv-SE` | "kör skriptet backup" | "lista mina skript" |

All the sentences of a language are in `ovos_skill_cmd/locale/<language>/`. To add or correct a translation, use OVOS Localize.

---
[Home](index.md) · [Next →](settings.md)
