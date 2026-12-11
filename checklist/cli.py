"""Print what a claim still needs, given what the veteran already has."""
import json
import sys

from checklist.rules import CLAIM_TYPES


def check(profile: dict, claim: str):
    rule = CLAIM_TYPES[claim]
    have = set(profile.get("evidence", []))
    done = [(k, v) for k, v in rule["needs"].items() if k in have]
    missing = [(k, v) for k, v in rule["needs"].items() if k not in have]
    return rule, done, missing


def report(profile, claim):
    rule, done, missing = check(profile, claim)
    out = [f"{profile['name']}: {rule['label']} ({rule['form']})"]
    out += [f"  [x] {v}" for _, v in done]
    out += [f"  [ ] MISSING: {v}" for _, v in missing]
    out.append(f"  Ready to file: {'yes' if not missing else 'no, ' + str(len(missing)) + ' item(s) missing'}")
    out += [f"  Tip: {t}" for t in rule["tips"]]
    out.append("  Not legal advice. Confirm current requirements on VA.gov.")
    return "\n".join(out)


if __name__ == "__main__":
    prof = json.load(open(sys.argv[1]))
    for c in prof["claims"]:
        print(report(prof, c))
