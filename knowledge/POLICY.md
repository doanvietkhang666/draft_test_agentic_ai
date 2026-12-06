## SHOP-NAME-01: Python function names
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/*.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Internal Python function names use snake_case. Exact external protocol identifiers required by a documented interface are exempt.

## SHOP-TIME-02: Event timestamps
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/clock*.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Persisted and cross-region event times must be timezone-aware UTC. Local-only presentation timestamps are exempt.

## SHOP-LOG-03: Event logging
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/events.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Use the injected structured logger for production events. Examples and test scripts may use print.

## SHOP-MONEY-04: Decimal fees
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/billing*.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Return Decimal for monetary rates and fractional-currency fees. Integer-cents helpers may return integers.

## SHOP-CHANNEL-05: Channel label
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/policy_window.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
The STORE label is required for new orders. KIOSK is retired.

## SHOP-PAGE-06: One-based pagination
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/paging.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Page one starts at offset zero. Page and size must be positive.

## SHOP-CATALOG-07: SKU lookup
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/*catalog*.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Preserve SKU identity through lookups. Avoid implicit substitutions.

## SHOP-RECEIPT-08: Receipt identifier
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/display.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Render order identifiers with a stable prefix and fixed digit count.

## SHOP-ORDER-09: Checkout accounting
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/orders.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Calculate percentage discount on a 0–100 scale. Add delivery charges to the invoice.

## SHOP-STOCK-10: Stock protection
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/inventory.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Reject quantities that cannot be reserved with the available stock.

## SHOP-STATE-11: Order transitions
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/transitions.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Only paid orders can be packed. Cancel only pending or paid orders.

## SHOP-AUDIT-12: Audit summary
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/audit_view.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Expose event kind and operational metrics only. Omit personal identifiers.

## SHOP-EXPORT-13: Customer export
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/export_view.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Output only customer-facing receipt and line fields. Keep internal notes and cost data private.

## SHOP-INPUT-14: Bounded inputs
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/request_limits.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Keep batches within 1–100 items and notes within 200 characters.

## SHOP-DIAG-15: Diagnostic projection
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/redaction.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Expose error types and explicitly allowlisted diagnostic tags only.

## SHOP-LOOKUP-16: Bounded lookup
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/normalize*.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Perform at most one lookup per input item and reuse its value.

## SHOP-PARTNER-17: External payload keys
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/partner.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Preserve documented partner field names including receiptId.

## SHOP-CURR-18: Currency display
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/*display.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Display two fractional digits and preserve negative signs.

## SHOP-BOUNDARY-19: Boundary coverage
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/*.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Public numeric-limit helpers require coverage at nearby boundaries.

## SHOP-SCOPE-20: Scope of demonstration code
```json
{"kind": "policy", "group": "team-a", "languages": ["python"], "scopes": ["src"], "path_patterns": ["src/fixture_shop/examples.py"], "policy_scope": "trusted-mainline", "status": "active"}
```
Example code must stay independent of external services and personal data.
