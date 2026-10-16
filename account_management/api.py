def get_account(repository, account_id):
    """GET /accounts/{account_id}"""
    account = repository.find(account_id)
    if account is None:
        return 404, {"error": "account not found"}
    return 200, {"id": account.account_id, "owner": account.owner, "state": account.state.value}


def close_account(repository, account_id):
    """POST /accounts/{account_id}/close"""
    account = repository.find(account_id)
    if account is None:
        return 404, {"error": "account not found"}
    account.close()
    return 200, {"id": account.account_id, "state": account.state.value}
