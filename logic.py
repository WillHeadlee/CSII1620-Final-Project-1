"""Window logic: connects the Qt Designer form to validation and storage."""

from PyQt6.QtWidgets import QRadioButton, QWidget

from gui import Ui_Form
from validation import validate_candidate, validate_voter_id
from vote_repository import VoteRepository
from voting_errors import VotingError

ERROR_STYLE: str = "color: #c0392b;"
SUCCESS_STYLE: str = "color: #1e8449;"


class Logic(QWidget, Ui_Form):
    """The voting window.

    Inherits the widgets from the generated Ui_Form and adds behaviour.
    """

    def __init__(self, repository: VoteRepository | None = None) -> None:
        """Build the window and wire up the submit button.

        Args:
            repository: Where votes are stored. A default CSV-backed
                repository is used when omitted.
        """
        super().__init__()
        self.setupUi(self)

        self.__repository: VoteRepository = repository or VoteRepository()
        self.__candidate_buttons: list[QRadioButton] = [
            self.jane_doe_radio,
            self.johnny_appleseed_radio,
        ]

        self.submit_button.clicked.connect(self.submit_vote)
        self.voter_id_input.returnPressed.connect(self.submit_vote)

    def submit_vote(self) -> None:
        """Validate the form, record the vote, and report the result.

        Any VotingError is shown in the status label instead of crashing
        the application. The form is cleared only after a successful vote.
        """
        try:
            voter_id = validate_voter_id(self.voter_id_input.text())
            candidate_name = validate_candidate(self.__get_selected_candidate())
            self.__repository.record_vote(voter_id, candidate_name)
        except VotingError as error:
            self.__show_status(str(error), ERROR_STYLE)
            return

        self.__show_status(f"Vote recorded for {candidate_name}.", SUCCESS_STYLE)
        self.__reset_form()

    def __get_selected_candidate(self) -> str | None:
        """Find the candidate whose radio button is checked.

        Returns:
            The selected candidate's name, or None if none is selected.
        """
        for button in self.__candidate_buttons:
            if button.isChecked():
                return button.text()
        return None

    def __show_status(self, message: str, style: str) -> None:
        """Display a message under the form.

        Args:
            message: Text to show.
            style: Qt style sheet used to color the message.
        """
        self.status_label.setStyleSheet(style)
        self.status_label.setText(message)

    def __reset_form(self) -> None:
        """Clear the voter ID and candidate choice for the next voter."""
        self.voter_id_input.clear()
        # Exclusive radio buttons cannot be unchecked, so lift that briefly.
        for button in self.__candidate_buttons:
            button.setAutoExclusive(False)
            button.setChecked(False)
            button.setAutoExclusive(True)
        self.voter_id_input.setFocus()
