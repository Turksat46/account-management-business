from account_management.account import Account, AccountState
from account_management.login import login
from account_management.repository import AccountRepository


def test_account_is_locked_after_three_failed_logins():
    repository = AccountRepository()
    repository.add(Account("1", "Ana", "ana@example.com"))
    for _ in range(3):
        assert login(repository, "ana@example.com", "wrong", lambda a, p: False) is None
    assert repository.find("1").state == AccountState.LOCKED
