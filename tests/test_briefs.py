from coaching_evidence_briefs import EvidenceClaim, build_brief


CLAIMS = [
    EvidenceClaim(
        claim_id="c1",
        sports={"track", "football"},
        populations={"trained_adult"},
        intervention="heavy sled sprint",
        outcome="acceleration",
        finding="May improve early acceleration when load preserves sprint mechanics.",
        direction="positive",
        confidence=0.82,
        citation="doi:10.0000/sled-1",
        caveats=["Evidence is short-term."],
    ),
    EvidenceClaim(
        claim_id="c2",
        sports={"track"},
        populations={"trained_adult"},
        intervention="heavy sled sprint",
        outcome="acceleration",
        finding="Very heavy loading may reduce transfer when mechanics change.",
        direction="negative",
        confidence=0.74,
        citation="doi:10.0000/sled-2",
        caveats=["Loading definitions vary."],
    ),
]


def test_builds_citation_backed_brief():
    brief = build_brief("track", "trained_adult", "heavy sled sprint", "acceleration", CLAIMS)
    assert len(brief.claims) == 2
    assert brief.citations == ["doi:10.0000/sled-1", "doi:10.0000/sled-2"]


def test_surfaces_evidence_disagreement():
    brief = build_brief("track", "trained_adult", "heavy sled sprint", "acceleration", CLAIMS)
    assert brief.has_disagreement
    assert "Conflicting directions" in brief.summary


def test_refuses_to_fill_evidence_gap():
    brief = build_brief("swimming", "youth", "parachute sprint", "turn speed", CLAIMS)
    assert brief.status == "insufficient_evidence"
    assert brief.citations == []
