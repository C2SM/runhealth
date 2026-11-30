import pytest

from runhealth import profile


@pytest.mark.parametrize(
    "pattern,want",
    [
        (r"Time step:\s+(\d+) model time", "model time"),
        (r"^\s*version: (\S+)", "version:"),
        (r"atmo runs on\s+(\d+) mpi processes", "mpi processes"),
        (r"WARNING PE:\s+(\d+)\s+(\S+)", "WARNING PE:"),
        # An alternation could bypass any literal, so no hint may be offered.
        (r"Constructing the (atmosphere|ocean) coupling frame", ""),
        (r"(alternative_long_thing|x) ab", ""),
        # Quantified characters are optional, so they must not end up in a hint.
        (r"colou?r report", "r report"),
        ("ab", ""),
    ],
)
def test_literal_hint_is_conservative(pattern, want):
    assert profile.literal_hint(pattern) == want


def test_literal_hint_never_lies():
    """Whatever hint we derive must appear in a string the pattern matches."""
    import re

    cases = [
        (r"Time step:\s+(\d+) model", "Time step:      7 model"),
        (r"^\s*revision: (\S+)", "  revision: abc"),
        (
            r"srun: error: (\S+): tasks? ([\d,\-]+): (.+)",
            "srun: error: nid1: tasks 1-2: Terminated",
        ),
    ]
    for pattern, sample in cases:
        hint = profile.literal_hint(pattern)
        assert re.search(pattern, sample), sample
        assert hint in sample


def test_bundled_profiles_load(profiles):
    assert {"slurm", "icon", "cray-mpich"} <= set(profiles)
    assert profiles["slurm"].always


def test_detection_composes_profiles(profiles):
    from pathlib import Path

    path = Path(__file__).parent / "fixtures" / "icon_success.log"
    names = [p.name for p in profile.detect(path, profiles)]
    assert names == ["slurm", "icon", "cray-mpich"]


def test_unknown_log_still_gets_the_generic_profile(profiles):
    from pathlib import Path

    path = Path(__file__).parent / "fixtures" / "not_a_log.log"
    assert [p.name for p in profile.detect(path, profiles)] == ["slurm"]


def test_select_rejects_unknown_names(profiles):
    with pytest.raises(KeyError):
        profile.select(["nope"], profiles)


def test_extra_profile_directory_is_picked_up(tmp_path):
    (tmp_path / "mine.yaml").write_text(
        "name: mine\ndescription: test\ndetect: ['hello world']\n"
        "fields:\n  greeting: {re: 'hello (\\w+)'}\n"
    )
    loaded = profile.load_all([tmp_path])
    assert "mine" in loaded
    assert loaded["mine"].fields[0].name == "greeting"


def _write(tmp_path, text):
    (tmp_path / "mine.yaml").write_text(text)
    return tmp_path


@pytest.mark.parametrize(
    "text, where",
    [
        ("name: x\ncontian: y\n", "contian: unknown key"),
        ("name: x\nfields:\n  v: {re: 'a(b)', contian: ab}\n", "fields.v.contian: unknown key"),
        ("name: x\npriority: high\n", "priority: expected an integer"),
        ("name: x\nalways: 1\n", "always: expected true or false"),
        ("name: x\nfields:\n  v: {re: 'a(b)', cast: integer}\n", "fields.v.cast: 'integer'"),
        ("name: x\noutcome:\n  - {re: '^ok', level: good}\n", "outcome[0].level: 'good'"),
        ("name: x\nmarkers:\n  m: 'a(b'\n", "markers.m: invalid regular expression"),
        ("name: x\ntables:\n  t: {kind: ruled}\n", "tables.t: missing key 'start'"),
        ("name: x\nthresholds: {stall_seconds: long}\n", "stall_seconds: expected"),
        (
            "name: x\noutput:\n  components:\n    atm:\n      variables:\n"
            "        t: {fail_abov: 1}\n",
            "output.components.atm.variables.t.fail_abov: unknown key",
        ),
        ("name: x\nschema_version: 2\n", "upgrade runhealth"),
    ],
)
def test_invalid_profiles_name_file_and_key(tmp_path, text, where):
    with pytest.raises(profile.ProfileError) as err:
        profile.load_dir(_write(tmp_path, text))
    assert "mine.yaml" in str(err.value)
    assert where in str(err.value)


def test_schema_version_is_optional(tmp_path):
    loaded = profile.load_dir(_write(tmp_path, "name: x\nfields:\n  v: 'a(b)'\n"))
    assert loaded["x"].fields[0].name == "v"


def test_bundled_profiles_state_the_schema_version():
    import yaml

    for f in profile.BUNDLED.glob("*.yaml"):
        data = yaml.safe_load(f.read_text())
        assert data["schema_version"] == profile.SCHEMA_VERSION, f
        profile.validate(data, f.name)


def test_cli_reports_a_broken_profile_without_traceback(tmp_path, capsys):
    from runhealth import cli

    _write(tmp_path, "name: x\nbogus: 1\n")
    assert cli.main(["--list-profiles", "--profile-dir", str(tmp_path)]) == 2
    err = capsys.readouterr().err
    assert "mine.yaml: bogus: unknown key" in err and "Traceback" not in err
