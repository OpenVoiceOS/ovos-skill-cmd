"""Compare the tables and examples of the pages with the code and the locale files."""
import ast
import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "ovos_skill_cmd"
LOCALE = PACKAGE / "locale"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK",
           "kab", "hi-IN", "bn-IN", "mwr"]
errors = []


def check(what, got, want):
    if got != want:
        errors.append(f"{what}: pages have {got!r}, code has {want!r}")


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(text, header):
    """Cells of the table whose header row starts with `header`."""
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(header)) + 2
    out = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        out.append([cell.strip() for cell in line.strip("|").split("|")])
    return out


def expand(template):
    """All sentences of a template with (a|b) and [x] syntax."""
    optional = re.search(r"\[([^\[\]]*)\]", template)
    if optional:
        template = template[:optional.start()] + f"({optional[1]}|)" + template[optional.end():]
        return expand(template)
    group = re.search(r"\(([^()]*)\)", template)
    if not group:
        return {" ".join(template.split())}
    return {s for alt in group[1].split("|")
            for s in expand(template[:group.start()] + alt + template[group.end():])}


def sentences(lang, name):
    text = (LOCALE / lang / name).read_text(encoding="utf-8")
    return {s for line in text.splitlines() if line.strip() for s in expand(line)}


def quoted(cell):
    return re.findall(r'"([^"]*)"', cell)


def says(sentence, lang, intent, slot="backup"):
    return sentence.replace(slot, "{script}") in sentences(lang, intent)


source = (PACKAGE / "__init__.py").read_text(encoding="utf-8")
tree = ast.parse(source)
readme, voice, settings = page("README.md"), page("docs/voice-commands.md"), page("docs/settings.md")

# settings keys and defaults
defaults = {}
for node in ast.walk(tree):
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == "get" and ast.unparse(node.func.value) == "self.settings"):
        value = node.args[1].value if len(node.args) > 1 else None
        defaults[node.args[0].value] = "not set" if value is None else f"`{json.dumps(value)}`"
if "self.settings.get('alias') or {}" in ast.unparse(tree):
    defaults["alias"] = "`{}`"
for name, text in (("README.md", readme), ("docs/settings.md", settings)):
    table = {r[0].strip("`"): r[1] for r in rows(text, "| Key |")}
    check(f"{name} settings", table, defaults)

# intents and dialogs
intents = sorted(a.value for n in ast.walk(tree) if isinstance(n, ast.Call)
                 and getattr(n.func, "id", "") == "intent_handler" for a in n.args)
check("intent table", sorted(r[0].strip("`") for r in rows(voice, "| Intent file |")), intents)
dialogs = sorted(p.name for p in (LOCALE / "en-US").glob("*.dialog"))
check("dialog table", sorted(r[0].strip("`") for r in rows(voice, "| Dialog |")), dialogs)

block = re.search(r"```text\n(.*?)```", voice, re.S)[1]
templates = sorted(line for line in block.splitlines() if line)
check("en-US templates", templates, sorted(
    line.strip() for f in intents
    for line in (LOCALE / "en-US" / f).read_text(encoding="utf-8").splitlines() if line.strip()))

# languages
table = rows(voice, "| Language |")
shipped = sorted(p.name for p in LOCALE.iterdir() if p.is_dir())
check("language order", [r[0].strip("`") for r in table],
      LEADERS + [lang for lang in shipped if lang not in LEADERS])
for lang, run, listing in table:
    lang = lang.strip("`")
    if lang not in shipped:
        check(f"{lang} row", (run, listing), ("not supported", "not supported"))
        continue
    for cell, intent in ((run, "run_script_command.intent"), (listing, "list_scripts.intent")):
        found = quoted(cell)
        if len(found) != 1 or not says(found[0], lang, intent):
            errors.append(f"{lang}: {cell} is not a sentence of {intent}")

# README examples
aliases = json.loads(re.search(r"```json\n(.*?)```", readme, re.S)[1])["alias"]
names = list(aliases)
spoken_list = ", ".join(names[:-1]) + " and " + names[-1]
if 'join_list(names, "and")' not in source:
    errors.append("the list answer is not join_list(names, \"and\")")
answers = {kind: set() for kind in ("running", "unknown_script", "no_scripts")}
for kind in answers:
    answers[kind] = sentences("en-US", f"{kind}.dialog")

for said, _, answer in rows(readme, "| You say |"):
    said, answer = quoted(said)[0], quoted(answer)
    alias = next((a for a in sorted([*names, "coffee"], key=len, reverse=True) if said.endswith(a)), None)
    if alias and says(said, "en-US", "run_script_command.intent", alias):
        if alias in aliases:
            want = {s.replace("{alias}", alias) for s in answers["running"]}
        else:
            want = {s.replace("{name}", alias) for s in answers["unknown_script"]}
        check(f"answers to {said!r}", set(answer), want)
    elif said in sentences("en-US", "list_scripts.intent"):
        check(f"answers to {said!r}", answer, [spoken_list])
    else:
        errors.append(f"{said!r} is not an en-US sentence")

empty = next(line for line in readme.splitlines() if line.startswith("With no alias"))
check("no_scripts answers", set(quoted(empty)), answers["no_scripts"])

for sentence, lang in re.findall(r'"([^"]+)" \(([a-z]{2}-[A-Z]{2})\)', readme):
    if not says(sentence, lang, "run_script_command.intent"):
        errors.append(f"README {lang}: {sentence!r} is not a sentence")

# skill id
project = tomllib.loads(page("pyproject.toml"))["project"]
skill_id = next(iter(project["entry-points"]["opm.skill"]))
for name in ("README.md", "AGENTS.md", "docs/settings.md"):
    if skill_id not in page(name):
        errors.append(f"{name} does not name the skill id {skill_id}")

print(f"compared: {len(defaults)} settings, {len(intents)} intents, {len(dialogs)} dialogs, "
      f"{len(table)} languages, {len(rows(readme, '| You say |'))} README sentences")
for error in errors:
    print(error)
print(f"differences: {len(errors)}")
raise SystemExit(1 if errors else 0)
