"""CSV-backed storage for cast votes."""

import csv
from collections import Counter
from pathlib import Path

from voting_errors import DuplicateVoteError, VoteStorageError

DEFAULT_VOTES_FILE: Path = Path(__file__).with_name("votes.csv")
CSV_HEADER: list[str] = ["voter_id", "candidate"]


class VoteRepository:
    """Stores votes in a CSV file and enforces one vote per voter ID.

    The file path is private; callers interact only through the public
    methods below.
    """

    def __init__(self, votes_file: Path = DEFAULT_VOTES_FILE) -> None:
        """Create a repository bound to a CSV file.

        Args:
            votes_file: Where votes are stored. The file (with a header
                row) is created on the first vote if it does not exist.
        """
        self.__votes_file: Path = votes_file

    def has_voted(self, voter_id: str) -> bool:
        """Report whether a voter ID already has a recorded vote.

        Args:
            voter_id: The validated voter ID to look up.

        Returns:
            True if the ID appears in the votes file, otherwise False.

        Raises:
            VoteStorageError: If the votes file cannot be read.
        """
        return any(row["voter_id"] == voter_id for row in self.__read_rows())

    def record_vote(self, voter_id: str, candidate_name: str) -> None:
        """Append a vote to the CSV file.

        Args:
            voter_id: The validated voter ID casting the vote.
            candidate_name: The name of the chosen candidate.

        Raises:
            DuplicateVoteError: If this voter ID has already voted.
            VoteStorageError: If the votes file cannot be read or written.
        """
        if self.has_voted(voter_id):
            raise DuplicateVoteError("This voter ID has already voted.")

        is_new_file = not self.__votes_file.exists()
        try:
            with self.__votes_file.open("a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                if is_new_file:
                    writer.writerow(CSV_HEADER)
                writer.writerow([voter_id, candidate_name])
        except OSError as error:
            raise VoteStorageError(f"Could not save vote: {error.strerror}") from error

    def get_totals(self) -> dict[str, int]:
        """Count the votes received by each candidate.

        Returns:
            A mapping of candidate name to number of votes.

        Raises:
            VoteStorageError: If the votes file cannot be read.
        """
        return dict(Counter(row["candidate"] for row in self.__read_rows()))

    def __read_rows(self) -> list[dict[str, str]]:
        """Load every stored vote.

        Returns:
            One dictionary per vote, keyed by the CSV header. An empty list
            if the file does not exist yet.

        Raises:
            VoteStorageError: If the file exists but cannot be read.
        """
        if not self.__votes_file.exists():
            return []

        try:
            with self.__votes_file.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except (OSError, csv.Error) as error:
            raise VoteStorageError(f"Could not read votes: {error}") from error
