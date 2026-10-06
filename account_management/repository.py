from .account import Account


class AccountRepository:
    """In-memory store; the Data Module provides the real persistence."""

    def __init__(self):
        self._accounts = {}

    def add(self, account: Account):
        self._accounts[account.account_id] = account

    def find(self, account_id: str):
        return self._accounts.get(account_id)

    def find_by_email(self, email: str):
        return next((a for a in self._accounts.values() if a.email.lower() == email.lower()), None)
