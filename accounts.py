from abc import ABC, abstractmethod

class UserAccount(ABC):
    def __init__(self, user_id, username, trainer_id=None):

        if not username or not username.strip():
            raise ValueError("Username cannot be empty or whitespace.")

        self.user_id = user_id
        self.username = username.strip()
        self.trainer_id = trainer_id

        @property
        def user_id(self):
            return self._user_id

        @property
        def username(self):
            return self._username

        @property
        def trainer_id(self):
            return self._trainer_id

        @property
        @abstractmethod
        def role(self):
            pass

        @abstractmethod
        def dashboard_options(self):
            pass

class AdminAccount(UserAccount):
    @property
    def role(self):
        return "admin"

    def dashboard_options(self):
        return [
            "Manage Members",
            "Manage Trainers",
            "Manage Membership Plans",
            "Manage Receptionists",
            "View Payment Reports"
        ]


class ReceptionistAccount(UserAccount):
    @property
    def role(self):
        return "receptionist"

    def dashboard_options(self):
        return [
            "Register Members",
            "View Members Records",
            "Manage Subscriptions",
            "Process Payments"
        ]

class TrainerAccount(UserAccount):

    @property
    def role(self):
        return "trainer"

    def dashboard_options(self):
        return [
            "View Assigned Members",
            "View Training Schedules",
            "View Assigned Members Progress"
        ]