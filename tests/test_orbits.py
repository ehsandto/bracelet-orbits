import hashlib
import json
import re
import sys
from itertools import permutations
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "fixtures/reversible.txt").read_bytes()
PATH = "ehsandto/bracelet-orbits/" + "a" * 40 + "/fixtures/reversible.txt"
DIGEST = hashlib.sha256(SOURCE).hexdigest()
COUNTS = {"BLUE": 2, "GREEN": 2, "RED": 2}


@pytest.fixture
def bracelet(direct_deploy):
    contract = direct_deploy(str(ROOT / "contracts/BraceletOrbits.py"))
    return contract, sys.modules[type(contract._instance).__module__]


def mock(vm, counts=COUNTS, reflection=True, *, tamper=False):
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + PATH) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {},
                                     "body": SOURCE + (b" " if tamper else b"")},
    })
    design = None if counts is None else {"counts": counts, "reflection": reflection}
    vm.mock_llm(".*BRACELET ORBIT BRIEF.*", json.dumps({"design": design}))


def test_bracelet_retains_source_and_fixed_colorings(bracelet, direct_vm):
    contract, _ = bracelet
    mock(direct_vm)
    result = contract.count(PATH, DIGEST)
    assert direct_vm.run_validator()
    assert result["source"].encode() == SOURCE
    assert result["design"] == {"counts": COUNTS, "reflection": True}
    assert result["arrangements"] == 11
    assert result["rotations"] == [90, 0, 0, 6, 0, 0]
    assert result["reflections"] == [6] * 6
    assert result["fixed_sum"] == 132 and result["group_size"] == 12


def test_validator_compares_counts_and_reflection_choice(bracelet, direct_vm):
    contract, _ = bracelet
    mock(direct_vm)
    contract.count(PATH, DIGEST)
    mock(direct_vm, dict(reversed(list(COUNTS.items()))))
    assert direct_vm.run_validator()
    mock(direct_vm, reflection=False)
    assert not direct_vm.run_validator()
    mock(direct_vm, {**COUNTS, "BLUE": 3, "GREEN": 1})
    assert not direct_vm.run_validator()
    mock(direct_vm, tamper=True)
    assert not direct_vm.run_validator()


def test_unresolved_design_withholds_count(bracelet, direct_vm):
    contract, _ = bracelet
    mock(direct_vm, None)
    result = contract.count(PATH, DIGEST)
    assert result["status"] == "UNRESOLVED"
    assert "arrangements" not in result
    assert direct_vm.run_validator()


def test_burnside_agrees_with_explicit_orbits(bracelet):
    _, module = bracelet
    for size in range(3, 8):
        for red in range(1, size):
            for blue in range(1, size - red + 1):
                counts = [red, blue, size - red - blue]
                multiset = [color for color, count in enumerate(counts) for _ in range(count)]
                words = set(permutations(multiset))
                for reflection in (False, True):
                    representatives = set()
                    for word in words:
                        forms = (word, word[::-1]) if reflection else (word,)
                        representatives.add(min(form[i:] + form[:i] for form in forms for i in range(size)))
                    assert module.count_orbits(counts, reflection)["arrangements"] == len(representatives)
