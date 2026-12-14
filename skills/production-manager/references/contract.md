# Scheduling contract

Supply 1–200 tasks. Each has a unique id and integer duration in a common time unit, zero for a milestone. Optional deps, resource, effort, rate per effort unit, requirements, acceptance, state and evidence follow the example. States are pending by default, running, failed or done. Done needs a cited evidence label. Include optional risks with task, probability from 0 to 1, loss in a shared currency and mitigation. Use decimal amounts as estimates, not ledger entries.

The utility returns one longest path and each activity’s unconstrained total slack. Ties may produce several zero-slack branches. Capacity is one job per named resource. Earliest feasible job wins, then longest remaining dependency path, then lexical ID. This heuristic does not prove optimality. A missing resource means unconstrained. Missing rate or effort makes that total unknown. All durations remain in the original baseline, including done work. For a forecast remove verified completed tasks and their edges, carry forward the current date, and replace in-progress durations with remaining estimates.

The synthetic example has a seven-unit dependency path, a ten-unit resource plan and cost 160. The failed recording affects the mix. Fix unknown predecessor IDs first. For a genuine cycle, separate revision work into a new milestone. Do not silently delete dependencies.
