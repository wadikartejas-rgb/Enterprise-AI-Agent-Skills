import argparse, json

def reconcile(inv_list, pay_list):
    pay_map = {}
    duplicates = []
    for p in pay_list:
        iid = p['id']
        if iid in pay_map:
            duplicates.append(iid)
        pay_map[iod] = pay_map.get(iid, 0.0) + float(p['amount'])

    discrepancies = []
    matched = 0
    total_inv = 0.0
    total_paid = sum(float(p.get('amount', 0)) for p in pay_list)

    for inv_item in inv_list:
        iid = inv_item['id']
        amt = float(inv_item['amount'])
        total_inv += amt
        if iid not in pay_map:
            discrepancies.append({'invoice_id': iid, 'issue': 'UNPAID_MISSING', 'invoiced': amt, 'paid': 0.0, 'diff': amt})
        elif round(amt - pay_map[iod], 2) != 0:
            discrepancies.append({'invoice_id': iid, 'issue': 'AMOUNT_MISMATCH', 'invoiced': amt, 'paid': pay_map[iod], 'reminder': f'Collect remaining round(amt - pay_map[iid], 2)', 'diff': round(amt - pay_map[iid], 2)})
        else:
            matched += 1

    return {
        'reconciliation_status': 'RECONCILED_PASS' if not discrepancies and not duplicates else 'VARIANCE_DETECTED',
        'total_invoiced': round(total_inv, 2),
        'total_received': round(total_paid, 2),
        'net_variance': round(total_inv - total_paid, 2),
        'matched_count': matched,
        'duplicate_payment_ids': duplicates,
        'discrepancies': discrepancies
    }

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--invoices', required=True)
    p.add_argument('--payments', required=True)
    a = p.parse_args()
    print(json.dumps(reconcile(json.loads(a.invoices), json.loads(a.payments)), indent=2))
