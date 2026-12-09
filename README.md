# Banking Studio

### Python fundamentals in an interactive banking workflow

**EBI Data Science & Machine Learning (AI) · Session 04 · Python · AI-assisted development**

[Live demo (after GitHub Pages deployment)](https://mohamedr456.github.io/python-banking-studio/) · [Python implementation](banking.py) · [Run locally](#getting-started)

Banking Studio V3 is an independent educational project that translates a Python console exercise into a responsive banking simulator. It demonstrates how programming fundamentals, input validation and state management support a simple business workflow, without introducing unnecessary banking features.

## Interface previews

**Dark dashboard — timestamped deposits and withdrawals**

![Banking Studio V3 dark dashboard with timestamped transactions](assets/dashboard-dark.webp)

<details>
<summary>Light theme and mobile view</summary>

### Light theme

![Banking Studio V3 light dashboard](assets/dashboard-light.webp)

### Mobile view

<img src="assets/mobile.webp" alt="Banking Studio V3 mobile interface" width="390">

</details>

## Learning and professional context

I developed this project during Session 04 of the Data Science & Machine Learning (AI) program at the [Egyptian Banking Institute (EBI)](https://ebi.gov.eg/), where we practiced Python fundamentals. The broader program explores machine learning, deep learning, generative AI, automation and their applications in banking. This exercise specifically focuses on programming foundations; it does not train a machine learning model or use AI for transaction decisions.

As a Technology Presales & Delivery Consultant at Cubic Information Systems, I am interested in how technical implementation follows business requirements. The exercise was an opportunity to translate an explicitly defined banking workflow into a functioning interface, then use AI-assisted development to improve the presentation while retaining the underlying rules.

## Scope and business rules

A simulated account starts with the password `1234` and a balance of **1,000 EGP**. The application permits three login attempts, followed by account lockout after three failures. A successfully authenticated user can perform five operations:

| Operation | Rules |
| --- | --- |
| Check balance | Display the current account balance. |
| Deposit | Accept a positive whole-number amount and add it to the balance. |
| Withdraw | Accept a positive whole-number amount only when sufficient funds are available. |
| Change password | Verify the current password; reject empty or identical replacements; update the password and require re-authentication. |
| Exit | Set the login flag to false and end the session. |

Invalid inputs do not modify the balance or end the authenticated session. Successful password changes preserve the balance, invalidate the previous password, and offer three new login attempts. Unlike password changes, Exit ends the simulation without opening another login prompt. Refreshing the page starts a new account simulation.

Each successful deposit and withdrawal creates a record containing the operation, amount, resulting balance, and local timestamp. Records are displayed newest first. Invalid operations do not create records. A successful password change preserves both the balance and transaction history. Amounts must contain 1–100 ASCII digits and represent a positive whole number.

## Python concepts demonstrated

| Concept | Application |
| --- | --- |
| Lists and indexing | `account[0]` stores the password; `account[1]` stores the balance. |
| Boolean flags | `logged_in` determines whether the account menu may be used. |
| For loops | Limit authentication to three attempts. |
| While loops | Continue the console menu while the user is authenticated. |
| Conditional statements | Route menu selections and enforce business rules. |
| String validation and type conversion | Reject invalid amounts before integer arithmetic. |
| Functions | The included Python reference factors repeated login logic into a reusable function. |
| State management | Preserve account information across operations and successful re-authentication. |

The included `banking.py` is a modular console implementation of the session exercise. It separates authentication, amount validation, transactions, balance display, password changes, and menu control into small functions. It uses `isascii()` with `isdigit()` so amount validation matches the browser's ASCII-digit rule. Both versions are deliberately limited to the exercise's five account operations, with timestamped financial transaction records.

## Session control flow

```mermaid
flowchart TD
    A[Start simulated account] --> B[Login: up to three attempts]
    B -->|Correct password| C[logged_in = True]
    B -->|Three failures| D[Account locked]
    C --> E[Account menu]
    E -->|Balance, deposit or withdraw| E
    E -->|Invalid password change| E
    E -->|Successful password change| F[Update password and set logged_in = False]
    F --> B
    E -->|Exit| G[Set logged_in = False and end session]
```

The password-change and exit cases illustrate why authentication state should be separated from account state. Logging out does not reset the balance; it only ends access to the menu. For example, changing a password after a deposit does not undo that deposit.

## Technical implementation

| Layer | Technology and approach |
| --- | --- |
| Console reference | Python 3, standard library only. |
| Interface | Semantic HTML5, CSS Grid/Flexbox and responsive layouts. |
| Web application logic | Vanilla JavaScript with event-driven form handlers and a Boolean login flag. |
| Amount handling | JavaScript `BigInt` for exact whole-number balance arithmetic; Python integers in the console version. |
| Feedback | Inline validation, success/error messages, remaining-attempt indicators and explicit session states. |
| Accessibility | Labeled forms, keyboard focus, status messages and light/dark themes. |
| Hosting | Static HTML, suitable for GitHub Pages; no backend, API keys, framework or database required. |

The browser implementation **mirrors the Python rules in JavaScript**; it does not execute Python in the browser or call a Python server. This is an intentional design choice that enables a lightweight, portable demo. The HTML contains the styling, scripts and visual assets needed to run the interface. Only the optional theme preference is stored locally; account state is held in memory.

## Transaction records

The web dashboard displays the time of each successful transaction, including seconds and the device's time zone. Python records timezone-aware ISO 8601 timestamps using the standard-library `datetime` module. The browser stores a `Date` per transaction and formats it in the device's local time zone. Both versions retain records in memory through password changes and re-authentication, and clear them on a new run or page refresh. No failed operation, login, or balance inquiry is recorded as a financial transaction.

The same five menu operations are retained. Transaction history is included in **Check balance** in Python and in the existing web workspace, not as a sixth banking operation.

## Getting started

### Web version

Open [the GitHub Pages demo](https://mohamedr456.github.io/python-banking-studio/) once it has been published, or download `index.html` and open it in a modern browser. The application requires JavaScript but no installation or internet connection for its core functionality.

### Python version

```bash
git clone https://github.com/mohamedr456/python-banking-studio.git
cd python-banking-studio
python banking.py
```

Use the demo password `1234`. No third-party Python packages are required.

### Suggested demonstration

1. Enter an incorrect password, then log in with `1234`.
2. Check the opening balance of 1,000 EGP, deposit 250 EGP, then withdraw 200 EGP.
3. Try withdrawing more than the available balance; observe that the balance remains 1,050 EGP.
4. Change the password to `5678` and confirm that the interface returns to login.
5. Try the old password, then authenticate with the new password; confirm that the 1,050 EGP balance is preserved.
6. Select Exit to end the session. Refresh for a new simulation. Review the timestamps and running balances in the transaction list before exiting.

## Validation

The V3 release passed **12 Python unit/integration tests** and **31 Chromium browser checks**. Tests covered successful transactions, rejected input, overdraft prevention, exact-balance withdrawals, timestamps, chronological display, three-attempt authentication, invalid password changes, forced logout, old-password rejection, preservation of balance and transaction history, exit, theme switching, mobile overflow and JavaScript runtime errors. The browser tests loaded the HTML into a fresh page; an initial timeout was corrected by resetting the test page between sessions.

Run the Python suite:

```bash
python -m unittest -v
```

This is functional testing, not a penetration test, exhaustive proof of correctness, or formal accessibility certification.

## AI-assisted development

The development process started with the Python exercise and its business rules. AI assistance was used to translate the logic into an event-driven web interface, improve the design, and test edge cases. The scope was deliberately refined after review to remove features outside the task. The learning objective is to understand the programming logic and validate the result, not merely to generate a polished interface.

## Limitations and responsible use

This is a **training simulator, not a real banking service**. The password is intentionally visible as a demo credential, account state is browser-local, and there is no production authentication, server-side authorization, encrypted credential storage, real money, persistent ledger or actual account connection. Do not enter personal or banking credentials. The use of EBI branding should be subject to permission for public distribution.

## Repository structure

```text
python-banking-studio/
├── index.html       # Standalone web simulation
├── banking.py       # Equivalent Python console exercise
├── README.md        # Documentation
├── test_banking.py  # Reproducible Python tests
├── .nojekyll        # Static hosting configuration
├── .gitignore       # Python cache and environment exclusions
├── LICENSE          # MIT license for original project code
└── assets/          # Actual interface screenshots
```

## Author

**Mohamed Rabea**  
Technology Presales & Delivery Consultant — Cubic Information Systems  
Data Science & Machine Learning (AI) Trainee — Egyptian Banking Institute (EBI)  
[GitHub](https://github.com/mohamedr456)

Special thanks to Cubic Information Systems for supporting my professional development, and to EBI, the Central Bank of Egypt, Egypt AI House and my instructor for the learning experience.

This is an independent, AI-assisted trainee project, not an official product of EBI or Cubic Information Systems. Institutional names and logos remain the property of their respective owners, are not covered by the MIT license for original project code, and do not imply organizational endorsement.
