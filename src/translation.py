import re


def flags(source, candidate):
    issues = []
    for name, pattern in [("digits", r"\d+"), ("placeholder", r"\{[^}]+\}")]:
        tokens = lambda s: sorted(re.findall(pattern, s.replace(",", "")))
        if tokens(source) != tokens(candidate):
            issues.append(name)
    if "not included" in source.lower() and "含まれていません" not in candidate:
        issues.append("review negation")
    return issues
