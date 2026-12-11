import pytest
from checklist.cli import check, report
from checklist.rules import CLAIM_TYPES


def test_missing_nexus_is_flagged():
    _, _, missing = check({"evidence": ["dd214", "current_diagnosis", "in_service_event"]}, "initial")
    assert [k for k, _ in missing] == ["nexus"]


def test_complete_claim_is_ready():
    needs = list(CLAIM_TYPES["increase"]["needs"])
    text = report({"name": "T", "evidence": needs}, "increase")
    assert "Ready to file: yes" in text


@pytest.mark.parametrize("claim", CLAIM_TYPES)
def test_every_claim_type_names_a_va_form_and_says_not_legal_advice(claim):
    text = report({"name": "T", "evidence": []}, claim)
    assert "VA Form" in text and "Not legal advice" in text


def test_supplemental_points_to_hlr_when_no_new_evidence():
    assert any("20-0996" in t for t in CLAIM_TYPES["supplemental"]["tips"])


def test_unknown_claim_type_is_an_error():
    with pytest.raises(KeyError):
        check({"evidence": []}, "made-up")
