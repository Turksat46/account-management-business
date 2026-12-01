import secrets
import time

SESSION_LIFETIME_SECONDS = 30 * 60


class SessionStore:
    def __init__(self):
        self._sessions = {}

    def create(self, account):
        token = secrets.token_urlsafe(32)
        self._sessions[token] = (account.account_id, time.time() + SESSION_LIFETIME_SECONDS)
        return token

    def account_id_for(self, token):
        entry = self._sessions.get(token)
        if entry is None or entry[1] < time.time():
            self._sessions.pop(token, None)
            return None
        return entry[0]

    def invalidate(self, token):
        self._sessions.pop(token, None)
