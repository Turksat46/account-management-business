from dataclasses import dataclass, field
from enum import Enum


class AccountState(Enum):
    ACTIVE = "active"
    LOCKED = "locked"
    CLOSED = "closed"


@dataclass
class Account:
    account_id: str
    owner: str
    email: str
    state: AccountState = AccountState.ACTIVE
    failed_logins: int = field(default=0)

    def lock(self):
        self.state = AccountState.LOCKED

    def close(self):
        self.state = AccountState.CLOSED
