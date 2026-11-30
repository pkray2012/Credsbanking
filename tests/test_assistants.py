"""One named assistant per language, configured in data/assistants.json."""

import json

from credsbanking.agent.claude_agent import system_prompt
from credsbanking.agent.offline import S
from credsbanking.assistants import ASSISTANTS_FILE, app_languages, assistant_for, assistant_name, load_assistants

INDIAN = {"hi", "bn", "mr", "gu", "pa", "ta", "te", "kn", "ml", "or", "as", "ur", "ne", "sd"}


def test_one_assistant_per_language():
    rows = load_assistants()
    codes = [a["lang"] for a in rows]
    assert len(codes) == len(set(codes)) == 15
    assert set(codes) == INDIAN | {"en"}
    names = [a["name"] for a in rows]
    assert len(names) == len(set(names)), "every assistant has its own name"
    for a in rows:
        for key in ("language", "language_native", "name", "name_native", "voice"):
            assert a[key], f"{a['lang']} is missing {key}"
        assert a["voice"] in {"female", "male", "any"}


def test_the_app_speaks_english_and_hindi_today():
    assert app_languages() == ["en", "hi"]


def test_names_and_fallback():
    assert assistant_name("en") == "Maya"
    assert assistant_name("hi") == "Asha" and assistant_name("hi", native=True) == "आशा"
    assert assistant_for("xx")["lang"] == "en"


def test_agents_introduce_themselves_by_their_configured_name():
    assert "**Maya**" in S["en"]["hello"]
    assert "**आशा**" in S["hi"]["hello"]
    assert "You are Maya" in system_prompt("en")
    assert "Asha (आशा)" in system_prompt("hi") and "feminine" in system_prompt("hi")


def test_no_trace_of_the_old_name():
    text = json.dumps(S, ensure_ascii=False) + system_prompt("en") + system_prompt("hi")
    assert "Setu" not in text and "सेतु" not in text
    assert "Setu" not in ASSISTANTS_FILE.read_text(encoding="utf-8")
