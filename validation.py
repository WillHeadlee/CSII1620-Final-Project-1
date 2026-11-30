"""Input validation for data typed or selected in the voting form."""

from voting_errors import InvalidVoterIdError, MissingCandidateError

VOTER_ID_LENGTH: int = 6


def validate_voter_id(raw_voter_id: str) -> str:
    """Check a voter ID typed by the user and return the cleaned value.

    A valid voter ID is exactly VOTER_ID_LENGTH ASCII digits. Surrounding
    whitespace is ignored.

    Args:
        raw_voter_id: The text exactly as it was entered in the form.

    Returns:
        The voter ID with surrounding whitespace removed.

    Raises:
        InvalidVoterIdError: If the ID is empty, the wrong length, or
            contains anything other than the digits 0-9.
    """
    voter_id = raw_voter_id.strip()

    if not voter_id:
        raise InvalidVoterIdError("Please enter your voter ID.")
    if not (voter_id.isascii() and voter_id.isdigit()):
        raise InvalidVoterIdError("Voter ID may only contain digits.")
    if len(voter_id) != VOTER_ID_LENGTH:
        raise InvalidVoterIdError(f"Voter ID must be {VOTER_ID_LENGTH} digits.")

    return voter_id


def validate_candidate(candidate_name: str | None) -> str:
    """Make sure a candidate was actually selected.

    Args:
        candidate_name: The selected candidate's name, or None / an empty
            string when nothing is selected.

    Returns:
        The candidate name with surrounding whitespace removed.

    Raises:
        MissingCandidateError: If no candidate was selected.
    """
    if candidate_name is None or not candidate_name.strip():
        raise MissingCandidateError("Please select a candidate.")

    return candidate_name.strip()
