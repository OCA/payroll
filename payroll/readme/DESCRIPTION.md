Manage your employee payroll records.

This module is a backport from Odoo SA and as such, it is not included
in the OCA CLA. That means we do not have a copy of the copyright on it
like all other OCA modules.

## Default salary structure

A default salary structure speeds up contract creation. Set it on the
company as the general default, and on an employee only when that
specific employee needs a different one; left empty on the employee,
the company default applies.
=======
## Opening Values

Each contract exposes an **Opening Values** tab to carry over reference
data when migrating from another payroll system: seniority date, opening
date, opening paid leave base and opening paid leave days balance. These
fields are created for use by each country's localization modules; in
this module alone they are only informational and drive no computation.
They become read-only once a payslip exists for the contract.
