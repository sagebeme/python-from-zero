import datetime as dt

from pydantic import BaseModel, ConfigDict, ValidationError


class Absence(BaseModel):
    """Who can't come to which meeting. `reason` is None if they didn't say."""

    model_config = ConfigDict(extra="forbid")

    member: str
    meeting: dt.date
    reason: str | None


def read_absence(answer: str) -> Absence | None:
    """Return the Absence in the model's `answer`, or None if it isn't valid JSON of the right shape.

    Small models often put a line ``` or ```json before the JSON and a line ``` after it. Those are taken off first.
    """
    text = answer.strip().removeprefix("```json").removeprefix("```").removesuffix("```")
    try:
        return Absence.model_validate_json(text)
    except ValidationError:
        return None
