from .briefs import EvidenceClaim, build_brief


def main() -> int:
    claims = [
        EvidenceClaim(
            "demo-1",
            {"track"},
            {"trained_adult"},
            "heavy sled sprint",
            "acceleration",
            "May improve early acceleration when mechanics are preserved.",
            "positive",
            0.82,
            "doi:10.0000/demo",
            ["Evidence is short-term."],
        )
    ]
    print(build_brief("track", "trained_adult", "heavy sled sprint", "acceleration", claims))
    return 0
