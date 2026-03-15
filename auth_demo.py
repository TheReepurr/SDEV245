# auth_demo.py
# ─────────────────────────────────────────────────────────────
# CIA Triad — CONFIDENTIALITY
#
# This script demonstrates confidentiality by enforcing role-based
# access control (RBAC). Sensitive operations (delete_user,
# reset_password) are gated behind the "admin" role. Even if a
# "user" is fully authenticated, the access-check layer ensures
# they never see or execute functions outside their privilege scope.
# Data and capabilities are disclosed only to those authorized —
# the defining property of Confidentiality in the CIA triad.
# ─────────────────────────────────────────────────────────────

# 1. Hardcoded user store (simulates an auth database)
USERS = {
    "alice": {"role": "admin"},
    "bob":   {"role": "user"},
}

# 2. Action registry — each action declares which roles may invoke it
ACTIONS = {
    "delete_user":     {"allowed": ["admin"],        "desc": "Delete a user account"},
    "reset_password":  {"allowed": ["admin"],        "desc": "Force-reset any password"},
    "view_dashboard":  {"allowed": ["admin", "user"],"desc": "View personal dashboard"},
    "export_all_data": {"allowed": ["user"],         "desc": "Export your own data"},
}

# 3. Login — returns a session dict (no password needed for this demo)
def login(username: str) -> dict:
    user = USERS.get(username)
    if not user:
        raise ValueError(f"Unknown user: {username}")
    print(f"  Logged in: {username!r}  role={user['role']!r}")
    return {"username": username, "role": user["role"]}

# 4. Access control check — enforced before every protected action
def check_access(session: dict, action: str) -> None:
    allowed_roles = ACTIONS[action]["allowed"]
    if session["role"] not in allowed_roles:
        raise PermissionError(
            f"[DENY] Role '{session['role']}' cannot perform '{action}'"
        )

# 5. Protected actions
def delete_user(session: dict, target: str = "charlie") -> None:
    check_access(session, "delete_user")
    print(f"  [OK] {session['username']} deleted user '{target}'")

def reset_password(session: dict, target: str = "dave") -> None:
    check_access(session, "reset_password")
    print(f"  [OK] {session['username']} reset password for '{target}'")

def view_dashboard(session: dict) -> None:
    check_access(session, "view_dashboard")
    print(f"  [OK] Showing dashboard to {session['username']}")

def export_all_data(session: dict) -> None:
    check_access(session, "export_all_data")
    print(f"  [OK] Exporting data for {session['username']}")

# ── Run scenarios ────────────────────────────────────────────
if __name__ == "__main__":
    print("\n── Scenario 1: admin can delete a user ──")
    alice = login("alice")
    delete_user(alice)

    print("\n── Scenario 2: user cannot delete a user ──")
    bob = login("bob")
    try:
        delete_user(bob)
    except PermissionError as e:
        print(f"  {e}")

    print("\n── Scenario 3: user can export their own data ──")
    export_all_data(bob)

    print("\n── Scenario 4: both roles can view the dashboard ──")
    view_dashboard(alice)
    view_dashboard(bob)