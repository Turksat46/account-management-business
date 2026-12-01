from .account import AccountState

MAX_FAILED_LOGINS = 3


def login(repository, email, password, check_password):
    # Safari autofill adds surrounding whitespace to the e-mail address
    account = repository.find_by_email(email.strip())
    if account is None or account.state != AccountState.ACTIVE:
        return None
    if not check_password(account, password):
        account.failed_logins += 1
        if account.failed_logins >= MAX_FAILED_LOGINS:
            account.lock()
        return None
    account.failed_logins = 0
    return account
