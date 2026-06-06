from dataclasses import dataclass
from typing import Iterable, List, Set


@dataclass(frozen=True)
class EvidenceClaim:
    claim_id: str
    sports: Set[str]
    populations: Set[str]
    intervention: str
    outcome: str
    finding: str
    direction: str
    confidence: float
    citation: str
    caveats: List[str]


@dataclass(frozen=True)
class EvidenceBrief:
    status: str
    summary: str
    claims: List[EvidenceClaim]
    citations: List[str]
    caveats: List[str]
    has_disagreement: bool


def build_brief(
    sport: str,
    population: str,
    intervention: str,
    outcome: str,
    claims: Iterable[EvidenceClaim],
) -> EvidenceBrief:
    matches = [
        claim
        for claim in claims
        if sport in claim.sports
        and population in claim.populations
        and claim.intervention.lower() == intervention.lower()
        and claim.outcome.lower() == outcome.lower()
    ]
    matches.sort(key=lambda claim: (-claim.confidence, claim.claim_id))
    if not matches:
        return EvidenceBrief(
            status="insufficient_evidence",
            summary="No governed evidence matches this sport, population, intervention, and outcome.",
            claims=[],
            citations=[],
            caveats=[],
            has_disagreement=False,
        )

    directions = {claim.direction for claim in matches}
    disagreement = len(directions) > 1
    prefix = "Conflicting directions are present. " if disagreement else ""
    summary = prefix + "Review the cited findings and caveats before applying them."
    return EvidenceBrief(
        status="evidence_available",
        summary=summary,
        claims=matches,
        citations=[claim.citation for claim in matches],
        caveats=[caveat for claim in matches for caveat in claim.caveats],
        has_disagreement=disagreement,
    )
