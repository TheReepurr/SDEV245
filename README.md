# Auth Demo — Role-Based Access Control in Python

A minimal Python script demonstrating authentication, role-based access control (RBAC), and the **Confidentiality** principle from the CIA triad. No frameworks, no dependencies — just plain Python.

---

## What it covers

- **Login simulation** — hardcoded users with assigned roles (no password hashing needed)
- **Role-based access control** — two roles (`admin` and `user`) with different permissions
- **Protected actions** — functions that enforce role checks before executing
- **CIA triad: Confidentiality** — sensitive operations are only accessible to authorized roles

---

## Roles & permissions

| Action             | admin | user |
|--------------------|:-----:|:----:|
| `delete_user()`    | ✅    | ❌   |
| `reset_password()` | ✅    | ❌   |
| `view_dashboard()` | ✅    | ✅   |
| `export_all_data()`| ❌    | ✅   |

---

## How it works

```
login(username)
    └── returns a session dict { username, role }

check_access(session, action)
    └── looks up allowed roles for the action
    └── raises PermissionError if role not permitted

protected_action(session)
    └── calls check_access() first
    └── executes only if access is granted
```

The `ACTIONS` dictionary acts as a central permission registry. Every protected function calls `check_access()` before doing anything — this single chokepoint is what enforces confidentiality.

---

## Getting started

No installation required. Runs on Python 3.6+.

```bash
git clone https://github.com/YOUR_USERNAME/auth-demo.git
cd auth-demo
python auth_demo.py
```

### Expected output

```
── Scenario 1: admin can delete a user ──
  Logged in: 'alice'  role='admin'
  [OK] alice deleted user 'charlie'

── Scenario 2: user cannot delete a user ──
  Logged in: 'bob'  role='user'
  [DENY] Role 'user' cannot perform 'delete_user'

── Scenario 3: user can export their own data ──
  [OK] Exporting data for bob

── Scenario 4: both roles can view the dashboard ──
  [OK] Showing dashboard to alice
  [OK] Showing dashboard to bob
```

---

## Project structure

```
auth-demo/
├── auth_demo.py   # Main script
└── README.md
```

---

## CIA triad: Confidentiality

This demo focuses on **Confidentiality** — ensuring that information and capabilities are only accessible to those authorized to have them.

Three mechanisms work together:

1. **Authentication** — `login()` verifies identity and binds a role to the session
2. **Authorization** — `check_access()` checks the session role against each action's allow-list before any code runs
3. **Least privilege** — each role only has access to what it needs; `user` cannot call admin functions, and vice versa for `export_all_data`

A user calling `delete_user()` hits a `PermissionError` before any sensitive operation executes — the data and capability remain confidential to unauthorized callers.

---

## Extending this demo

Some directions to take this further:

- Add password hashing with `bcrypt` or `hashlib`
- Swap the hardcoded user store for a SQLite database
- Add a third role (e.g. `moderator`) with a different permission set
- Implement session tokens (JWT) instead of passing a dict
- Wrap the functions as HTTP endpoints using Flask or FastAPI

---

## License

MIT
