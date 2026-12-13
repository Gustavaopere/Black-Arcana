# Mojang 1.21.1 metadata revalidation (separate provenance note)

Date (UTC): 2026-12-09
Scope: provenance note only. This file does **not** alter historical sealed contract/report hashes in `EXACT-FOOD-BUILDER-CONTRACT-1.0.10.json` or `EXACT-ENCHANTABLE-ITEM-CONTRACT-1.0.10.json`.

## Observed upstream drift
- Mojang 1.21.1 version-manifest metadata SHA-1 drifted upstream:
  - old: `ff7ef54488da4a711f3c8a781a9f79105bbe801a`
  - new: `4ff15ed09cdf54e6fc68fed9f24ac0b6a5cad437`
- Pinned client/mappings SHA-256 remained identical:
  - client SHA-256: `499f6897d1837516680f3114072d8106e11c9adcd933fe5cf051b551089b0c99`
  - mappings SHA-256: `140c47931cccc8fc9e4c22d7603e2d714d1a953a146f51ea7397d95c955536ec`

## Reproduced reference reports (identical content except metadata/normalization)
- Food Builder reference report (`docs/qa/alexscaves_1010_food_builder_reference.py`):
  - run: `44319361784`
  - job: `134853907680`
  - reproduced report sha256: `9b87940b8f2fddf1bd1f8c289604f9bb937d02a1a51a223c666ee508dd6ec598`
  - historical sealed sha256 retained in contract: `7eeb6cfcb82dbe38406c5c5241d6955a10826a66610fe8d1d732e7906189fb50`
- Enchantable Item boundary report (`docs/qa/alexscaves_1010_enchantable_item_boundary.py`):
  - run: `44313906227`
  - job: `134834846277`
  - reproduced report sha256: `f28f7fb9069283bd68feb950e9732da38f4567b29bc0330706478214fe8fca35`
  - historical sealed sha256 retained in contract: `2666fde10c15277042eea741f770c0bab4e1487ac0d0730b37494e47a45adf5d`

## Interpretation
- The drift is limited to Mojang metadata SHA-1 and deterministic LF normalization of reproduced report output.
- No pinned client/mappings bytes changed; no Alex's Caves 1.0.10/1.1.3 object contract hashes were changed by this note.
- Historical seals remain authoritative; this note preserves reproducible provenance for the metadata revalidation without propagating hash changes across certificate chains.
