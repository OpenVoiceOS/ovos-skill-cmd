# Containers
<!-- agent-hint
covers: how to start a command on the host when the skill runs in a container
source: ovos_skill_cmd/__init__.py
generated: no
verify: grep -n "subprocess.Popen" ovos_skill_cmd/__init__.py
see: settings.md
-->

This page shows one way to start a command on the host when the skill runs in a container.

The skill starts each command where the skill itself runs. In a container, the command sees the programs and files of the container. To act on the host, you need a channel between the two. This example uses a named pipe.

## The example

The example controls Kodi, which runs on the host. The host folder `/storage/ovos/config` is mounted in the container as `/home/ovos/.config/mycroft`.

1. Create the pipe on the host:

    ```bash
    mkfifo /storage/ovos/config/joespipe
    ```

2. Run this script on the host. It reads the pipe and runs what it reads:

    ```bash
    #!/bin/bash
    while true; do eval "$(cat /storage/ovos/config/joespipe)"; done
    ```

3. Add aliases that write into the pipe. Keep `shell` set to `true`, because the redirection needs a shell:

    ```json
    {
      "alias": {
        "kodi restart": "echo \"systemctl restart kodi\" > /home/ovos/.config/mycroft/joespipe",
        "kodi mute": "echo \"kodi-send --action=\\\"Mute\\\"\" > /home/ovos/.config/mycroft/joespipe",
        "kodi louder": "echo \"kodi-send --action=\\\"VolumeUp\\\"\" > /home/ovos/.config/mycroft/joespipe",
        "kodi lower": "echo \"kodi-send --action=\\\"VolumeDown\\\"\" > /home/ovos/.config/mycroft/joespipe",
        "kodi pause": "echo \"kodi-send --action=\\\"PlayerControl(Play)\\\"\" > /home/ovos/.config/mycroft/joespipe",
        "kodi stop": "echo \"kodi-send --action=\\\"PlayerControl(Stop)\\\"\" > /home/ovos/.config/mycroft/joespipe"
      }
    }
    ```

4. Restart OpenVoiceOS, then say "run command kodi mute".

The script on the host runs all text that a program writes into the pipe. Restrict the write access to the pipe. Give the user that runs the script only the rights that the commands need.

A [Stack Overflow answer](https://stackoverflow.com/questions/32163955/how-to-run-shell-script-on-host-from-docker-container) describes the named pipe method.

---
[← Prev](settings.md) · [Home](index.md)
