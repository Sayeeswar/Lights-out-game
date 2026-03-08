# Reflex Authentication, State, Events, and Forms — Practical Explanation

This document explains several Reflex concepts that often appear in authentication examples but are not clearly explained in the official documentation.

Topics covered:

* `authenticated_user_info`
* `@rx.cached_var`
* `LoginState.redir`
* `rx.event.EventSpec | list[rx.event.EventSpec]`
* `return type(self).successful_registration`
* `.is_hydrated`
* Reflex Local Auth
* Authentication features and architecture

---

# 1. `authenticated_user_info`

`authenticated_user_info()` is used to access the **currently logged-in user**.

It comes from **Reflex Local Auth**, not from core Reflex.

It reads the **user stored in the session** after login.

Example:

```python
from reflex_local_auth import authenticated_user_info
import reflex as rx


class DashboardState(rx.State):

    @rx.var
    def username(self) -> str:
        user = authenticated_user_info()
        return user.username if user else "Guest"
```

What happens internally:

```
User logs in
↓
Session cookie created
↓
User data stored in backend session
↓
authenticated_user_info() retrieves that data
```

Typical attributes:

```
user.id
user.username
user.email
user.is_authenticated
```

---

# 2. `@rx.cached_var`

`@rx.cached_var` defines a **computed state variable that is cached**.

Normal computed variable:

```python
@rx.var
def total(self):
    return sum(self.items)
```

This runs **every time the UI re-renders**.

Cached version:

```python
@rx.cached_var
def total(self):
    return sum(self.items)
```

This runs **only when its dependencies change**.

Example:

```python
class Stats(rx.State):

    numbers: list[int] = [1, 2, 3]

    @rx.cached_var
    def mean(self):
        return sum(self.numbers) / len(self.numbers)
```

Recomputed only if `numbers` changes.

Why this matters:

Reflex apps re-render frequently. Expensive calculations should not execute repeatedly.

---

# 3. `LoginState.redir`

`redir` usually means **redirect after login**.

Example:

```python
class LoginState(rx.State):

    def redir(self):
        return rx.redirect("/dashboard")
```

Usage:

```python
class LoginState(rx.State):
  def random(self):
    on_submit=LoginState.redir
```

Execution flow:

```
User submits login form
       ↓
Login validated 
       ↓
redir() event runs 
       ↓
Browser navigates to dashboard
```

---

# 4. `rx.event.EventSpec | list[rx.event.EventSpec]`

This is a **Python type hint**.

It means a function may return:

```
One event
or
Multiple events
```

Single event example:

```python
return rx.redirect("/dashboard")
```

Multiple events example:

```python
return [
    rx.toast("Login successful"),
    rx.redirect("/dashboard")
]
```

Events represent **frontend actions triggered by backend state functions**.

Common events include:

```
redirect
toast
set_value
download
clear_local_storage
```

---

# 5. `return type(self).successful_registration`

This syntax appears in event handlers.

Example:

```python
class RegisterState(rx.State):

    def register(self):
        if success:
            return type(self).successful_registration
```

Why not:

```
self.successful_registration
```

Explanation:

```
self.method     → bound instance method
type(self).method → class method reference
```

Reflex requires **class-level references** for event handlers so it can serialize them.

Example:

```python
class AuthState(rx.State):

    def login(self):
        return type(self).login_success

    def login_success(self):
        return rx.redirect("/dashboard")
```

---

# 6. `.is_hydrated`

This relates to **React hydration**.

Hydration process:

```
Server renders HTML
        ↓
Browser loads JavaScript
        ↓ 
Frontend connects to backend state
```

During the connection phase the state is not yet ready.

Reflex exposes:

```
   State.is_hydrated
```

Example:

```python
rx.cond(
    State.is_hydrated,
    dashboard(),
    rx.text("Loading...")
)
```

Meaning:

```
If frontend connected to backend state
    show page
Else
    show loading UI
```

Without this you may get **hydration mismatch errors**.

---

# 7. Reflex Local Auth

Reflex Local Auth is a **separate authentication library**.

It is not part of core Reflex.

Package:

```
reflex-local-auth
```

Installation:

```
pip install reflex-local-auth
```

Purpose:

Provide **simple authentication for Reflex apps without external providers**.

---

# 8. Features of Reflex Local Auth

Main capabilities:

```
User registration
Login and logout
Password hashing
Session management
Authenticated routes
User database
Password reset
```

It acts like a lightweight authentication system similar to Django auth.

---

# 9. Typical Project Structure

A common structure using Local Auth:

```
app/
│
├── app.py
├── states/
│
├── pages/
│
└── auth/
    ├── login.py
    ├── register.py
    └── auth_state.py
```

Authentication logic usually lives inside the `auth` directory.

---

# 10. Minimal Login Example

### State

```python
import reflex as rx
from reflex_local_auth import login_user


class LoginState(rx.State):

    username: str = ""
    password: str = ""

    def login(self):

        user = login_user(self.username, self.password)

        if user:
            return rx.redirect("/dashboard")

        return rx.toast("Invalid credentials")
```

---

### Login Page

```python
def login_page():

    return rx.form(

        rx.input(
            placeholder="username",
            on_change=LoginState.set_username
        ),

        rx.input(
            type="password",
            placeholder="password",
            on_change=LoginState.set_password
        ),

        rx.button(
            "Login",
            type="submit"
        ),

        on_submit=LoginState.login
    )
```

---

# 11. Protecting Pages

Local Auth provides a decorator for **protected routes**.

Example:

```python
from reflex_local_auth import require_login


@require_login
def dashboard():
    return rx.text("Secret dashboard")
```

If the user is not logged in:

```
User redirected to login page
```

---

# 12. Password Security

Passwords are automatically **hashed before storage**.

Typical hashing method:

```
bcrypt
```

So passwords are never stored in plain text.

---

# 13. Session Handling

Login flow:

```
User logs in
↓
Session cookie created
↓
Backend stores user ID
↓
authenticated_user_info() reads the session
```

This is how Reflex remembers logged-in users.

---

# 14. Password Reset

Local Auth also supports password reset.

Typical flow:

```
User clicks "forgot password"
↓
Reset token generated
↓
User receives reset link
↓
User updates password
```

---

# 15. Why Reflex Provides Local Auth

Many dashboard developers needed:

```
Simple login system
No OAuth setup
No external providers
Minimal configuration
```

Local Auth provides this as a **plug-and-play authentication layer**.

---

# 16. Conceptual Architecture

Think of Reflex apps like this:

```
Reflex Core
    UI Components
    State Management
    Event System

Reflex Local Auth
    User accounts
    Login and registration
    Sessions
    Password management
```

Local Auth integrates with Reflex state and events to provide authentication functionality.

---

# Summary

Key ideas:

```
authenticated_user_info() → current logged-in user
@rx.cached_var → cached computed state
LoginState.redir → redirect event
EventSpec → frontend action triggered by backend
type(self).method → class-level event reference
.is_hydrated → frontend state connection ready
Reflex Local Auth → plugin providing authentication
```

Understanding these pieces helps explain how Reflex connects 
**UI events → Python state → frontend updates → authentication logic**.
