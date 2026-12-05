# Water Bolt Tick Limits — Evidence (1.1.3)

**Object:** `WaterBoltEntity.tick()`
**Provider:** `alexscaves`

## Causal Divergence Analysis (1.0.10 vs 1.1.3)
Investigation of `WaterBoltEntity` tick method bytecode shows hardcoded tick limits for arcing/seeking behavior:
- Arcing active check: `tickCount <= 3`
- Tick phase 1: `tickCount < 20`
- Tick phase 2: `tickCount < 40`

These limits are functionally identical to the 1.0.10 baseline behavior, confirming that the perceived divergence in homing behavior was not due to structural changes in the tick method, but rather environmental or capability-related interactions in the modpack context.

**Status:** Verified as functionally equivalent.
