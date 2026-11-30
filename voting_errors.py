"""Custom exception hierarchy for the voting application."""


class VotingError(Exception):
    """Base class for every error the voting application raises on purpose."""


class InvalidVoterIdError(VotingError):
    """Raised when a voter ID does not match the required format."""


class MissingCandidateError(VotingError):
    """Raised when a vote is submitted without choosing a candidate."""


class DuplicateVoteError(VotingError):
    """Raised when a voter ID has already cast a vote."""


class VoteStorageError(VotingError):
    """Raised when the votes file cannot be read or written."""
