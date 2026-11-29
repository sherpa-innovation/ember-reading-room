"""A report's life: draft, preliminary, final; after final, only addenda."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime
from enum import Enum


class Status(Enum):
    DRAFT = "draft"
    PRELIMINARY = "preliminary"
    FINAL = "final"


@dataclass(frozen=True)
class Report:
    accession: str
    text: str
    author: str
    status: Status = Status.DRAFT
    signed_by: str | None = None
    signed_at: datetime | None = None
    addenda: tuple[tuple[str, str, datetime], ...] = field(default_factory=tuple)  # (text, by, at)


def edit(report: Report, text: str) -> Report:
    if report.status is Status.FINAL:
        raise ValueError("a final report is never edited: add an addendum")
    return replace(report, text=text)


def preliminary(report: Report) -> Report:
    if report.status is not Status.DRAFT:
        raise ValueError(f"only a draft becomes preliminary, not a {report.status.value} report")
    return replace(report, status=Status.PRELIMINARY)


def sign(report: Report, radiologist: str, now: datetime) -> Report:
    """The report made final, signed by `radiologist`."""

    if report.status is Status.FINAL:
        raise ValueError("the report is final already")
    if not report.text.strip():
        raise ValueError("an empty report can't be signed")
    return replace(report, status=Status.FINAL, signed_by=radiologist, signed_at=now)


def addendum(report: Report, text: str, by: str, now: datetime) -> Report:
    if report.status is not Status.FINAL:
        raise ValueError("an addendum is for a final report: edit the draft instead")
    if not text.strip():
        raise ValueError("an addendum needs its text")
    return replace(report, addenda=(*report.addenda, (text, by, now)))
