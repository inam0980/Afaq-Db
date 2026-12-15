# Afaq Db

> Project summary from TokenCap. `tokencap make` rebuilds it; `tokencap analyze health` says whether it still matches the code.

- Type: Django
- Indexed: 313 files in 18 modules
- Core features: Leave (models), Jobs (factories), Zatca (__init__), Customers (models), Invoicing (models), Security (models), Contracts (models), Tests (services)

## How to work here

- Before a task: call MCP `tokencap_files` with the task; it returns the files to read, ranked, in this chat. `tokencap_search` finds a symbol or text; `tokencap_impact` lists callers before an edit.
- Without MCP: `tokencap ask "<task>"` writes the same list, with why, to `.tokencap/context.md`.
- Before a commit: `tokencap analyze review` writes `.tokencap/review.md`: changed areas, risk and the tests to run.
- Decisions worth keeping go in `.tokencap/memory.json` through `tokencap analyze memory add`.
- Follow the rules below, never hard-code secrets, and never skip validation at API boundaries.
- Playbooks in the TokenCap skill: New Codebase Onboarding, Code Review, Refactoring, Debugging, Architecture Review and Verification, Session Handoff.

## Project memory

- Nothing recorded yet. Record a decision, constraint, gotcha or convention with `tokencap analyze memory add`.

## Rules

- `config/`: Configuration lives in config/ - never hard-code secrets (e.g. `config/__init__.py`)
- `jobs/`: Background jobs live in jobs/ - do not run side effects from request handlers (e.g. `jobs/costing.py`)
- `migrations/`: Database migrations live in migrations/ - never edit old migrations (e.g. `contracts/migrations/0001_initial.py`)
- `tests/`: Tests live in tests/ - co-locate unit tests near the file under test (e.g. `backups/tests/__init__.py`)
- Write tests for all service-layer functions

## Tech stack

- Languages: Python
- Frameworks: Django

## Architecture

Pattern: Modular

No end-to-end layered dependency chain was verified from the import graph; treat this repository as modular until a concrete flow is established. Middleware modules are present; inspect their imports before treating them as request-wide interceptors. **Leave (models)** is the largest detected subsystem by file count. Detected subsystems: Unclassified, Leave (models), Jobs (factories), Zatca (__init__), Customers (models).

Important files (understand these before changing code):
- `hr/models.py`
- `hr/tests/factories.py`
- `invoicing/models.py`
- `payroll/models.py`
- `jobs/models.py`
- `expenses/tests/factories.py`
- `expenses/models.py`
- `customers/tests/factories.py`
- `core/money.py`
- `customers/models.py`

Subsystems:
- **Unclassified**: 84 files, HIGH, central `guardModernizeDelegation.mjs`
- **Leave (models)**: 51 files, HIGH, central `models.py`; uses Contracts (models), Customers (models), Jobs (factories)
- **Jobs (factories)**: 34 files, HIGH, central `models.py`; uses Tests (services), Invoicing (models), Leave (models)
- **Zatca (__init__)**: 31 files, HIGH, central `__init__.py`; uses Invoicing (models), Jobs (factories)
- **Customers (models)**: 29 files, HIGH, central `models.py`; uses Jobs (factories), Invoicing (models), Leave (models)
- **Invoicing (models)**: 24 files, HIGH, central `models.py`; uses Customers (models), Leave (models), Jobs (factories)
- **Security (models)**: 12 files, MEDIUM, central `models.py`; uses Jobs (factories)
- **Contracts (models)**: 10 files, HIGH, central `models.py`; uses Leave (models), Invoicing (models), Customers (models)
- **Tests (services)**: 8 files, HIGH, central `services.py`
- **Payroll (__init__)**: 7 files, HIGH, central `__init__.py`; uses Invoicing (models), Leave (models)

## Constitution

Score: 92 / 100

Never violate:
- `CONST-SEC-E58E40` (CRITICAL): Encryption implementation must remain algorithm-compatible.
- `CONST-SEC-A2EA57` (CRITICAL): Environment variable files (.env) must never be committed to version control.
- `CONST-COMP-9F837A` (CRITICAL): GDPR compliance - personal data handling must preserve user rights (consent, erasure, portability).
- `CONST-COMP-B625B2` (CRITICAL): HIPAA compliance - protected health information (PHI) handling must remain compliant.
- `CONST-COMP-9F1C07` (CRITICAL): Audit logging must always be written and never removed.
- `CONST-FLOW-88E4F2` (CRITICAL): Authentication Flow is repository-critical and must remain intact end-to-end.
- `CONST-FLOW-260936` (CRITICAL): Payment Flow is repository-critical. Checkout must complete reliably.
- `CONST-FLOW-FEB65F` (CRITICAL): User Registration Flow must remain functional. New users must be able to create accounts.

Full constitution: `tokencap analyze constitution` (MCP `tokencap_constitution`).

## Risk and review

HIGH: Config, Contracts (default_clauses), Contracts (models), Customers (models), Database, Invoicing (models), Jobs (factories), Leave (models), Payments, Payroll (__init__), Tests (services), Unclassified: contracts/migrations, Unclassified: core/migrations, Unclassified: customers/migrations, Unclassified: expenses/migrations, Unclassified: hr/migrations, Unclassified: invoicing/migrations, Unclassified: jobs/migrations, Unclassified: leave/migrations, Unclassified: loans/migrations, Unclassified: payroll/migrations, Unclassified: security/migrations, Unclassified: zatca/migrations, Zatca (__init__)

Check the blast radius before editing (MCP `tokencap_impact`). Where marked, review all listed files together.

- HIGH **Config**: Configuration controls runtime behavior. Misconfiguration causes outages. Shared dependency chain (4 files). Central file: __init__.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `jobs/migrations/0003_alter_job_options_historicaljobmaterial_and_more.py`, `config/` (__init__.py, asgi.py), `core/tests/test_settings.py`
- HIGH **Contracts (default_clauses)**: Contracts (default_clauses) contains 2 modules with elevated risk. Most-connected file: default_clauses.py (1 importers). Shared dependency chain (2 files). Central file: default_clauses.py with 1 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `contracts/migrations/0002_default_clauses.py`, `contracts/default_clauses.py`
- HIGH **Contracts (models)**: Contracts (models) contains 10 modules with elevated risk. Most-connected file: models.py (9 importers). Shared dependency chain (10 files). Central file: models.py with 9 importers. Changes here affect 4 neighboring module(s) outside this cluster. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `contracts/` (models.py, __init__.py, services.py, forms.py, views.py, admin.py, urls.py), `contracts/tests/` (factories.py, test_contracts.py, test_views.py), `core/management/commands/seed_demo.py`, `core/money.py`, `expenses/validators.py`, `hr/constants.py`
- HIGH **Customers (models)**: Customers (models) contains 29 modules with elevated risk. Most-connected file: models.py (15 importers). Shared dependency chain (29 files). Central file: models.py with 15 importers. Changes here affect 4 neighboring module(s) outside this cluster. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `customers/` (models.py, __init__.py, forms.py), `hr/` (validators.py, constants.py), `expenses/` (validators.py, models.py), `dataimport/` (reading.py, importers.py), `contracts/migrations/0001_initial.py`, `customers/migrations/0001_initial.py`, `core/` (validators.py, money.py), `dataimport/tests/helpers.py`, `contracts/models.py`, `leave/models.py`
- HIGH **Database**: Database layer holds all persistent state. Schema changes can corrupt or lose data. Shared dependency chain (2 files). Central file: 0002_seed_leave_types.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `leave/migrations/0002_seed_leave_types.py`, `payroll/migrations/0002_seed_gosi_rates.py`
- HIGH **Invoicing (models)**: Invoicing (models) contains 24 modules with elevated risk. Most-connected file: models.py (25 importers). Shared dependency chain (24 files). Central file: models.py with 25 importers. Changes here affect 4 neighboring module(s) outside this cluster. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `invoicing/` (models.py, services.py, balances.py, __init__.py, vat_return.py, zatca.py, views.py, forms.py), `core/money.py`, `invoicing/tests/factories.py`, `contracts/models.py`, `core/tests/test_money.py`, `expenses/validators.py`, `jobs/costing.py`
- HIGH **Jobs (factories)**: Jobs (factories) contains 34 modules with elevated risk. Most-connected file: models.py (20 importers). Shared dependency chain (34 files). Central file: models.py with 20 importers. Changes here affect 4 neighboring module(s) outside this cluster. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `jobs/` (models.py, costing.py, services.py), `expenses/tests/factories.py`, `expenses/` (models.py, __init__.py, services.py), `customers/tests/factories.py`, `jobs/tests/factories.py`, `core/views.py`, `config/urls.py`, `backups/services.py`, `invoicing/` (balances.py, models.py)
- HIGH **Leave (models)**: Leave (models) contains 51 modules with elevated risk. Most-connected file: models.py (40 importers). Shared dependency chain (51 files). Central file: models.py with 40 importers. Changes here affect 4 neighboring module(s) outside this cluster. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `hr/` (models.py, forms.py), `hr/tests/factories.py`, `payroll/` (models.py, services.py), `leave/` (models.py, services.py), `loans/` (models.py, __init__.py), `payroll/tests/factories.py`, `contracts/forms.py`, `expenses/forms.py`, `invoicing/forms.py`, `jobs/forms.py`
- HIGH **Payments**: Payment flows handle financial transactions. Errors cause revenue loss and compliance issues. Shared dependency chain (1 files). Central file: 0005_alter_invoice_options.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `invoicing/migrations/0005_alter_invoice_options.py`
- HIGH **Payroll (__init__)**: Payroll (__init__) contains 7 modules with elevated risk. Most-connected file: __init__.py (5 importers). Shared dependency chain (7 files). Central file: __init__.py with 5 importers. Changes here affect 4 neighboring module(s) outside this cluster. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `payroll/` (__init__.py, calculations.py, forms.py, views.py, urls.py), `core/tests/test_money.py`, `payroll/tests/test_calculations.py`, `core/money.py`, `loans/tests/` (test_payroll.py, test_views.py), `jobs/costing.py`
- HIGH **Tests (services)**: Tests (services) contains 8 modules with elevated risk. Most-connected file: services.py (7 importers). Shared dependency chain (8 files). Central file: services.py with 7 importers. Changes here affect 1 neighboring module(s) outside this cluster. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `backups/` (services.py, __init__.py), `backups/management/commands/` (backup.py, restore.py), `backups/tests/` (test_commands.py, test_dashboard.py, test_real_postgres.py, test_services.py), `core/views.py`
- HIGH **Unclassified: contracts/migrations**: Unclassified: contracts/migrations contains 1 modules with elevated risk. Shared dependency chain (1 files). Central file: __init__.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `contracts/migrations/__init__.py`
- HIGH **Unclassified: core/migrations**: Unclassified: core/migrations contains 1 modules with elevated risk. Shared dependency chain (1 files). Central file: __init__.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `core/migrations/__init__.py`
- HIGH **Unclassified: customers/migrations**: Unclassified: customers/migrations contains 1 modules with elevated risk. Shared dependency chain (1 files). Central file: __init__.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `customers/migrations/__init__.py`
- HIGH **Unclassified: expenses/migrations**: Unclassified: expenses/migrations contains 2 modules with elevated risk. Shared dependency chain (2 files). Central file: 0003_expense_job_historicalexpense_job.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `expenses/migrations/` (0003_expense_job_historicalexpense_job.py, __init__.py)
- HIGH **Unclassified: hr/migrations**: Unclassified: hr/migrations contains 1 modules with elevated risk. Shared dependency chain (1 files). Central file: __init__.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `hr/migrations/__init__.py`
- HIGH **Unclassified: invoicing/migrations**: Unclassified: invoicing/migrations contains 3 modules with elevated risk. Shared dependency chain (3 files). Central file: 0001_initial.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `invoicing/migrations/` (0001_initial.py, 0003_historicalinvoice_kind_historicalinvoice_original_and_more.py, __init__.py)
- HIGH **Unclassified: jobs/migrations**: Unclassified: jobs/migrations contains 2 modules with elevated risk. Shared dependency chain (2 files). Central file: 0001_initial.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `jobs/migrations/` (0001_initial.py, __init__.py)
- HIGH **Unclassified: leave/migrations**: Unclassified: leave/migrations contains 1 modules with elevated risk. Shared dependency chain (1 files). Central file: __init__.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `leave/migrations/__init__.py`
- HIGH **Unclassified: loans/migrations**: Unclassified: loans/migrations contains 2 modules with elevated risk. Shared dependency chain (2 files). Central file: 0001_initial.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `loans/migrations/` (0001_initial.py, __init__.py)
- HIGH **Unclassified: payroll/migrations**: Unclassified: payroll/migrations contains 5 modules with elevated risk. Shared dependency chain (5 files). Central file: 0001_initial.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `payroll/migrations/` (0001_initial.py, 0003_historicalpayrollrun_payrollrun_historicalpayslip_and_more.py, 0004_historicalpayslip_leave_days_payslip_leave_days.py, 0005_historicalpayslip_loan_deduction_and_more.py, __init__.py)
- HIGH **Unclassified: security/migrations**: Unclassified: security/migrations contains 2 modules with elevated risk. Shared dependency chain (2 files). Central file: 0001_initial.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `security/migrations/` (0001_initial.py, __init__.py)
- HIGH **Unclassified: zatca/migrations**: Unclassified: zatca/migrations contains 3 modules with elevated risk. Shared dependency chain (3 files). Central file: 0001_initial.py with 0 importers. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `zatca/migrations/` (0001_initial.py, 0002_onboarding.py, __init__.py)
- HIGH **Zatca (__init__)**: Zatca (__init__) contains 31 modules with elevated risk. Most-connected file: __init__.py (14 importers). Shared dependency chain (31 files). Central file: __init__.py with 14 importers. Changes here affect 4 neighboring module(s) outside this cluster. Changes in this group carry HIGH risk - review all listed files together.
  Review together: `zatca/` (__init__.py, services.py, models.py, constants.py, api.py, signing.py, qr.py, xml_builder.py, hashing.py), `zatca/tests/` (fake_zatca.py, test_xml.py), `core/views.py`, `invoicing/` (views.py, models.py)
- MEDIUM **Config (wsgi)**: Config (wsgi) contains 3 modules with elevated risk. Most-connected file: wsgi.py (2 importers).
  Key files: `config/wsgi.py`, `core/management/commands/serve.py`, `core/tests/test_serve.py`
- MEDIUM **Security (models)**: Security (models) contains 12 modules with elevated risk. Most-connected file: models.py (4 importers).
  Key files: `config/` (settings.py, urls.py), `security/` (views.py, __init__.py, admin.py)
- MEDIUM **Tools (__init__)**: Tools (__init__) contains 6 modules with elevated risk. Most-connected file: __init__.py (2 importers).
  Key files: `core/tests/test_i18n.py`, `tools/` (__init__.py, i18n.py, ar_translations.py, break_check.py)
