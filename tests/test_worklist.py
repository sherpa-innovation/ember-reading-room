from datetime import datetime, timedelta

import pytest

from reading_room.worklist import CLAIM_TIMEOUT, Priority, Study, claim, ordered

NOW = datetime(2026, 11, 27, 9, 0)


def _study(accession, priority=Priority.ROUTINE, minutes_ago=10, modality="CT", **kw):
    return Study(accession, modality, priority, NOW - timedelta(minutes=minutes_ago), **kw)


def test_the_most_urgent_comes_first_then_the_longest_waiting():
    studies = [_study("A", minutes_ago=50), _study("B", Priority.STAT, minutes_ago=1), _study("C", minutes_ago=90)]
    assert [s.accession for s in ordered(studies, NOW)] == ["B", "C", "A"]


def test_a_claimed_study_leaves_the_list_until_its_claim_times_out():
    held = _study("A", claimed_by="dr-lee", claimed_at=NOW - timedelta(minutes=5))
    stale = _study("B", claimed_by="dr-lee", claimed_at=NOW - CLAIM_TIMEOUT)
    assert [s.accession for s in ordered([held, stale], NOW)] == ["B"]


def test_the_list_filters_by_modality():
    assert [s.accession for s in ordered([_study("A"), _study("B", modality="MR")], NOW, modality="MR")] == ["B"]


def test_another_radiologists_live_claim_is_refused():
    held = claim(_study("A"), "dr-lee", NOW)
    with pytest.raises(ValueError, match="being read by dr-lee"):
        claim(held, "dr-osei", NOW + timedelta(minutes=1))
    assert claim(held, "dr-osei", NOW + CLAIM_TIMEOUT).claimed_by == "dr-osei"


def test_a_claim_needs_a_radiologist():
    with pytest.raises(ValueError):
        claim(_study("A"), " ", NOW)
