# OVOS Cmd Skill
<!-- agent-hint
covers: what the Cmd skill does, install, what to say, settings
source: ovos_skill_cmd/__init__.py, ovos_skill_cmd/locale/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill runs shell scripts and other commands by voice. You give each command a spoken name, called an alias. The skill runs the command immediately and asks for no confirmation.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-cmd
```

The `--prerelease=allow` flag is necessary because the stable release on PyPI does not contain all that these pages describe. Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.

The skill uses the Unix module `pwd`, so it does not load on Windows. It needs no API key.

## Quickstart

The skill runs only the commands that you list. Put them in the `settings.json` file of the skill. The default path is `~/.config/mycroft/skills/ovos-skill-cmd.openvoiceos/settings.json`.

```json
{
  "alias": {
    "backup": "/home/ovos/scripts/backup.sh",
    "generate report": "/home/ovos/scripts/generate_report.sh"
  }
}
```

Restart OpenVoiceOS, then say "run script backup".

## What to say

The answers in this table use the two aliases of the quickstart.

| You say | Result | It answers |
| :--- | :--- | :--- |
| "run script backup" | Runs `backup.sh` | "running backup script" or "running backup command" |
| "launch command generate report" | Runs `generate_report.sh` | "running generate report command" or "running generate report script" |
| "execute script backup" | Runs `backup.sh` | "running backup script" or "running backup command" |
| "run script coffee" | Runs nothing: `coffee` is not an alias | "I don't know a script called coffee" |
| "list my scripts" | Says the alias names | "backup and generate report" |
| "what commands do you know" | Says the alias names | "backup and generate report" |

With no alias in the settings, the list question has two possible answers. They are "I don't have any scripts configured" or "No commands are set up yet".

The skill also has other languages. Examples are "executa o script backup" (pt-PT), "lance le script backup" (fr-FR) and "starte das skript backup" (de-DE). See [voice commands](docs/voice-commands.md).

## Settings

| Key | Default | Effect |
| :--- | :--- | :--- |
| `alias` | `{}` | Maps each spoken name to a command. |
| `shell` | `true` | Runs the command through a shell. |
| `user` | not set | Leave it unset. See [settings](docs/settings.md#user). |

Anyone who can talk to the assistant can start each command that you list. Read [settings](docs/settings.md) before you add a command that deletes data or changes the system.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | The intents, the answers and the supported languages. |
| [Settings](docs/settings.md) | Each settings key, the settings file and how a command runs. |
| [Containers](docs/containers.md) | How to start a command on the host from a container. |
| [OVOS technical manual: utilities skills](https://openvoiceos.github.io/beta-technical-manual/skill-examples-utilities/) | This skill among the other system skills of OpenVoiceOS. |

## Credits

Åke Forslund wrote the skill. OpenVoiceOS maintains it.

## License

Apache License 2.0. See [LICENSE.txt](LICENSE.txt).
