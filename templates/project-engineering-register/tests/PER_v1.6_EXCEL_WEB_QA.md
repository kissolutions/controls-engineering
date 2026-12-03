# PER v1.6 Microsoft Excel for web smoke review

Date: 2026-12-03. Result: passed the checks below.

Tested an independent copy of `PROJECT_PER_v1.6.xlsx` in Microsoft Excel for the web using synthetic data. Original SHA-256: `90eb5390d15d5431c949d17ed49d8b451464db63d8d2e92f720ce0f302183103`. The distributed blank master was not edited during this review.

| Check | Observed result |
| --- | --- |
| Open workbook | Editing view opened with all 18 worksheets and no repair prompt |
| Charter editing | Project-name and controls-platform fields accepted synthetic values |
| Custom Charter row | Added a custom label at A44 and value at B44; both were visible after reload |
| Work-package lookups | WP PROGRESS resolved the synthetic package code and primary scope from WORK PACKAGES |
| Progress input and display | E2 = 0.5 and F2 = 0.25 displayed as 50% engineering and 25% programming |
| Dashboard rollup | Matching DASHBOARD A3 resolved the package code and displayed 50% engineering and 25% programming |
| Completion update | Changed WP PROGRESS E2 to 1; DASHBOARD E3 displayed 100%, including after reload |
| Progress-row consistency check | WORK PACKAGES R2 changed from NO PROGRESS ROW to OK after adding its matching WP PROGRESS row |
| ISSUES dropdown | open, answered, closed, deferred and superseded available; open selected |
| Save/reopen | Reloaded workbook without a repair prompt; controls-platform and custom Charter entries persisted |

This is a representative Microsoft web-engine smoke test, not exhaustive verification of every formula or validation rule. Desktop Excel, print pagination, PDF export, a real-project pilot and version-specific desktop behavior remain untested. Scripted structural and blank-template checks are recorded separately. No workbook defect was observed in the checks above.

Synthetic populated review copies remain separate from the blank release. Do not initialize a project from a populated QA copy. No account identifiers, private links or client data are included in this report.
