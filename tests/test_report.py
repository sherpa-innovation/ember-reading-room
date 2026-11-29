from datetime import datetime

import pytest

from reading_room.report import Report, Status, addendum, edit, preliminary, sign

NOW = datetime(2026, 11, 27, 10, 0)


def test_a_draft_becomes_preliminary_then_final_when_signed():
    report = sign(preliminary(Report("A1", "No acute findings.", "dr-lee")), "dr-lee", NOW)
    assert report.status is Status.FINAL and report.signed_by == "dr-lee" and report.signed_at == NOW


def test_a_final_report_is_never_edited_only_added_to():
    final = sign(Report("A1", "No acute findings.", "dr-lee"), "dr-lee", NOW)
    with pytest.raises(ValueError, match="addendum"):
        edit(final, "Changed.")
    amended = addendum(final, "Compared with the prior study: stable.", "dr-osei", NOW)
    assert amended.text == "No acute findings." and amended.addenda[0][1] == "dr-osei"


def test_an_empty_report_is_not_signed_and_an_addendum_needs_a_final_report():
    with pytest.raises(ValueError):
        sign(Report("A1", "  ", "dr-lee"), "dr-lee", NOW)
    with pytest.raises(ValueError):
        addendum(Report("A1", "Draft.", "dr-lee"), "More.", "dr-lee", NOW)
