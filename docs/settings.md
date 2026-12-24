# Settings
<!-- agent-hint
covers: settings file, settings keys and defaults, how a command runs
source: ovos_skill_cmd/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md, containers.md
-->

This page lists the settings of the skill and tells you how it runs a command.

## Example

```json
{
  "alias": {
    "backup": "/home/ovos/scripts/backup.sh",
    "generate report": "/home/ovos/scripts/generate_report.sh"
  },
  "shell": true
}
```

## The settings file

The default path is `~/.config/mycroft/skills/ovos-skill-cmd.openvoiceos/settings.json`. The environment variable `XDG_CONFIG_HOME` replaces `~/.config`. The environment variable `OVOS_CONFIG_BASE_FOLDER` replaces `mycroft`.

The skill reads `alias` and `user` when it loads. Restart OpenVoiceOS after you change one of them. It reads `shell` each time that it runs a command.

The release 0.2.11 on PyPI has the skill id `ovos-skill-cmd.forslund`, so it keeps its settings in a different folder. If you upgrade from that release, copy your `settings.json` to the path above.

## Keys

| Key | Default | Effect |
| :--- | :--- | :--- |
| `alias` | `{}` | Maps each spoken name to a command. |
| `shell` | `true` | Runs the command through a shell. |
| `user` | not set | The name of a system user. Leave it unset. |

### alias

Each key is the name that you say. Each value is the command. Write the key exactly as the speech recognition writes your words. Keys in lower case with no punctuation are a good start.

The words that you speak only select an alias. They do not become part of the command.

### shell

With `true`, the value of the alias goes to the system shell. You can use pipes, redirections and `&&`.

With `false`, the skill splits the value into a program and its arguments, and starts the program directly. Use `false` if the command needs no shell feature.

### user

Do not set `user` to restrict what a command can do. It is not a reliable way to run a command as another user. To restrict the commands, run OpenVoiceOS as a system user that has only the rights that they need.

If `user` names a user that the system does not have, the skill does not load.

## How a command runs

1. The skill says the `running` answer.
2. It starts the command as a separate process on the machine that runs the skill.
3. It does not wait for the process. It does not read the output or the exit code.

When a HiveMind satellite sends the request to this skill, the command does not run on the satellite.

If the system cannot start the process, it writes the error to the log and asks the audio service to play an error sound. With `shell` set to `true`, a wrong program name inside the command gives no error sound, because the shell itself starts.

The skill sends no input to the command. Do not use a command that asks for a password or for an answer. Use a full path for each script and file.

The skill writes each command to the log, so do not put a password or a token in a command.

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](containers.md)
