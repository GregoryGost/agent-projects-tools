# Game Design in practice

## A reversible decision

Consider a timed route with a short risky crossing and a long safe path. The design intent is a trade between speed and reliability. Before the fork, establish what shows the remaining time, risk, alternate route and any irreversible commitment.

| Probe | Required observation | Failure to investigate |
| --- | --- | --- |
| First arrival | Both choices can be discovered in time | Camera hides the safe path |
| Failed crossing | Recovery cost and retry state are clear | Repeated penalty on reload |
| Experienced play | Different constraints can change the preferred route | A free restart always dominates |
| Later progression | An upgrade changes the intended decision | One upgrade removes all future tradeoffs |

Trace two strategies from the same start. If players never choose the safe path, first establish whether they saw it, understood it and could execute the turn. Only then change the payoff. A scripted success demonstrates reachability. A player explaining the tradeoff without coaching provides different evidence.

## When systems interact

Write a short sequence that joins two mechanics. For example, spending the final resource to unlock a route can leave no resource for the mandatory return. Test ordering, checkpoint placement and recovery. Preserve intentional difficulty if a documented escape remains visible and available.

## Further reading

- [Hunicke, LeBlanc and Zubek, MDA](https://www.cs.northwestern.edu/~hunicke/pubs/MDA.pdf) connects rule choices, emergent behavior and intended experience.
