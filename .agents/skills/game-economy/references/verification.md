# Game Economy in practice

## Verify a conversion ledger

Example with whole units. A batch consumes 3 raw units, produces 2 finished units in 4 minutes and costs 1 coin. Start with 10 raw, 0 finished and 5 coins. Two completed batches leave 4 raw, 4 finished and 3 coins. Selling 3 finished at 4 coins each leaves 4 raw, 1 finished and 15 coins. A transfer to another player needs a matching entry at the other owner.

For each stock compare closing balance with opening plus inflows minus outflows. Count reserved and available stock once each if disjoint. At cancellation before completion test the specified consumption point. At cancellation after completion ensure the output and full refund cannot both survive unless explicitly designed.

## Stress the progression curve

The isolated station produces 0.5 finished units per simulated minute at full utilization. If raw supply is only 0.3 units per minute in the long run, the same recipe supports at most 0.2 finished units per minute once initial stock runs out. Include transport and demand before claiming achievable income.

Compare reward per active minute and per elapsed minute. Repeat a suspected profitable cycle with the same initial capacity, fees, travel and stock replenishment. For variable prices compare a fixed basket over matched time windows and separate changes in mix or quality.

## Further reading

- [Machinations framework basics](https://machinations.io/docs/framework-basics), [sources](https://machinations.io/docs/sources) and [drains](https://machinations.io/docs/drains) provide a vocabulary for resource flows.
