"""Pure spend-correction proposal. No writes, provider access or apply entry point."""
KEY = 'HOS:008:P05:13_rods_spread:J2241:t1'


def propose_spend_correction(rows, *, at, by):
    """Return a proposed row, or None if this take already has a negative correction.

    A later guarded apply must read under the destination lock and append only after
    independent review, merge, reader deployment verification and shared reversal.
    """
    reversal = 'flow:reversal:' + KEY
    for row in rows:
        if row.get('id') == reversal:
            if (row.get('kind') != 'spend' or row.get('pool') != 'flow'
                    or row.get('charge') != KEY or row.get('amount') != -100):
                raise ValueError('reversal identity collision; review required')
            return None
        if (row.get('kind') == 'spend' and row.get('pool') == 'flow'
                and isinstance(row.get('amount'), (int, float)) and row['amount'] < 0
                and KEY in f"{row.get('charge', '')} {row.get('what', '')}"):
            return None
    original = [r for r in rows if r.get('id') == 'flow:spend:' + KEY]
    if (len(original) != 1 or original[0].get('kind') != 'spend'
            or original[0].get('pool') != 'flow' or original[0].get('amount') != 100
            or original[0].get('charge') != KEY or original[0].get('film') != 'HOS:008'):
        raise ValueError('needs exactly one original exported Flow spend of 100')
    if not at or not by:
        raise ValueError('proposal requires actual correction time and recorder')
    return dict(amount=-100, at=at, by=by, charge=KEY, film='HOS:008', id=reversal,
                kind='spend', pool='flow', source='shared-flow',
                what='J2241 generation failed; no observed debit; J4653 ruling section 2')
