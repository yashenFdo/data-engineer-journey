# Week 1 • Why totals drift
A customer presses Pay once. The app sends the same message twice after a timeout. A second, genuinely different message cancels the order. Counting messages as orders would produce three orders. Collapsing every message by order ID before sorting could hide the cancellation.

**Event grain** is one change. **Order grain** is one purchase. **Snapshot** is its latest state as of a chosen time. Here the latest known state is ordered by business day then event ID. In a real system require a reliable source version. Arrival is the observation day. It is not delivery time.

## Contract
event_id identifies an event. Exact copies are retries. Different payloads sharing an ID must be quarantined in your extension. The starter DISTINCT handles exact copies only. order_id identifies the purchase. customer_id and region are synthetic. day and arrival are integer day offsets starting at 1. cents is an integer in one fictional currency. Missing amounts are unknown. All 100 incomplete paid rows in this fixture later have cancellations. Cancelled orders contribute zero even when their amount is populated. No partial refunds, taxes or currency conversion. The sales metric is active order value, not an accounting ledger.

## Walkthrough
1. In events.csv, filter order 130. Observe how a cancellation can arrive before the payment. Draw both timelines.
2. Open lab.py and trace generate → raw → events → latest → sales. Write one sentence on what each view removes.
3. Run py lab.py 1. Reconcile 200 repeated rows and 1,000 genuine later updates. Check missing amounts with py lab.py 2 and delays with py lab.py 4.
4. Run py lab.py 19 and explain the gap. Run py lab.py test. Expected active value is 92,516,300 cents. Replay changes raw volume only.
5. Copy lab.py. In the copy introduce another paid event with an existing event_id and a different amount. Detect it with GROUP BY event_id HAVING count(*)>1 on events. Save the conflict and prevent publication. Document the rejected row and the recovery command.

## Self-test
- Why is deduplication by order_id unsafe?
- A delayed event has an earlier source day. Should it overwrite the current state?
- Does the replay test guarantee correctness for conflicting payloads?

Answers: it loses legitimate transitions. An older event must not override a newer source state. Replay tests only identical retries here, so add a conflict test.
