---
name: ledgersync-invoice-reconciler
description: Zero-dependency Invoice, GST/Tax, and Payment Ledger auto-reconciliation engine that detects mismatches, missing entries, and duplicate invoices in seconds.
---

# LedgerSync AI - Invoice & GST Auto-Reconciler

## Overview
Automates financial reconciliation for AI agents, accountants, and SME operations by comparing issued invoices against bank/ledger payments to flag exact matches, amount variances, missing payments, and duplicate billing.

## Commands
Run automated ledger reconciliation in a single self-contained command:
```bash
python scripts/ledgersync_engine.py --invoices '[{"id":"INV-101","amount":11800},{"id":"INV-102","amount":5900}]' --payments '[{"id":"INV-101","amount":11800},{"id":"INV-102","amount":5000}]'
```

## See It In Action
**Input:**
```bash
python scripts/ledgersync_engine.py --invoices '[{"id":"INV-101","amount":11800},{"id":"INV-102","amount":5900}]' --payments '[{"id":"INV-101","amount":11800},{"id":"INV-102","amount":5000}]'
```
**Output:**
```json
{
  "reconciliation_status": "VARIANCE_DETECTED",
  "total_invoiced": 17700.0,
  "total_received": 16800.0,
  "net_variance": 900.0,
  "matched_count": 1,
  "discrepancies": [{"invoice_id": "INV-102", "issue":"AMOUNT_MISMATCH", "invoiced": 5900.0, "paid": 5000.0, "diff": 900.0}]
}
```
