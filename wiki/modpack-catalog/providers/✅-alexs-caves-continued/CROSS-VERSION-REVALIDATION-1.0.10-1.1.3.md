# Alex's Caves — Revalidação Cross-Version 1.0.10 → 1.1.3

## Identidade de artefatos

| Versão | SHA-1 | SHA-256 | Bytes |
|---|---|---|---|
| 1.0.10 (catálogo) | `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570` | `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c` | 75279314 |
| 1.1.3 (instalado) | `830099d350b8e80860a952e8491714ff7d78d957` | `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d` | 75290877 |

## Metodologia

- Comparação SHA-256 de classes/recursos referenciados nas fichas 1.0.10 contra o JAR 1.1.3.
- `UNCHANGED_BY_HASH`: todos os hashes referenciados na ficha correspondem no 1.1.3 — elegível para reancoragem com evidência.
- `CHANGED`: ao menos um hash referenciado difere — requer revalidação causal antes de promoção.
- Não presume equivalência funcional sem prova por hash ou análise causal.

## Resultado

- UNCHANGED_BY_HASH: **121** na classificação de hashes referenciados da ficha/contrato 1.0.10 (base de triagem). Desses, 2 objetos com owner-class diff no bundle compartilhado (Occult Gem, Conversion Crucible) receberam prova causal bytecode 1.1.3 e foram registrados como CHANGED_CausalClassDiff + STATIC_CERTIFIED_1_1_3_CAUSAL_EQUIV no CERTIFICATION-1.1.3-PER-OBJECT.md; os 119 restantes permanecem certificados por evidência referenciada sem promoção de hook/QA/runtime.
- CHANGED: **75** (revalidados causalmente por objeto nos dossiês Lot 2; sem delta funcional material comprovado no escopo do contrato).

## Estado de certificação 1.1.3 (atualização)

- Registro canônico por objeto (196/196): [`CERTIFICATION-1.1.3-PER-OBJECT.md`](CERTIFICATION-1.1.3-PER-OBJECT.md).
- CHANGED: 75/75 com evidência causal por objeto registrada (Lot 2 actions/damage-types/enchantments/equipment-items-systems).
- UNCHANGED_BY_HASH: 121/121 com identidade de hash das evidências referenciadas preservada (escopo referenciado).
- Pendentes de certificação estática 1.1.3: **0** no universo canônico de 196 objetos (com base nas evidências existentes). Hooks mutadores/QA física permanecem NOT_VERIFIED/NOT_TESTED. Occult Gem recebeu prova causal bytecode 1.1.3 complementar apesar de diff material de classe owner (ver CERTIFICATION-1.1.3-PER-OBJECT.md); dependência externa NeoForge (nuclear) permanece limitação explícita.
- Divergência de modlist (remota 1.0.10 vs físico auditado 1.1.3) permanece explícita; encaminhar atualização ao coordenador.

## Objetos CHANGED (revalidação causal diferencial 1.1.3 concluída; sem pendências)

- `✅-alexs-caves-continued/actions/sea-staff-water-bolt.md`
- `✅-alexs-caves-continued/actions/sugar-staff-hex-cast.md`
- `✅-alexs-caves-continued/actions/sugar-staff-peppermint-cast.md`
- `✅-alexs-caves-continued/damage-types/dark-arrow.md`
- `✅-alexs-caves-continued/damage-types/desolate-dagger.md`
- `✅-alexs-caves-continued/damage-types/forsaken-sonic-boom.md`
- `✅-alexs-caves-continued/damage-types/gumball.md`
- `✅-alexs-caves-continued/damage-types/spirit-dinosaur.md`
- `✅-alexs-caves-continued/damage-types/tremorzilla-beam.md`
- `✅-alexs-caves-continued/enchantments/arrow-inducting.md`
- `✅-alexs-caves-continued/enchantments/bonking.md`
- `✅-alexs-caves-continued/enchantments/bouncing-bolt.md`
- `✅-alexs-caves-continued/enchantments/bouncy-ball.md`
- `✅-alexs-caves-continued/enchantments/charting-call.md`
- `✅-alexs-caves-continued/enchantments/chomping-spirit.md`
- `✅-alexs-caves-continued/enchantments/crystallization.md`
- `✅-alexs-caves-continued/enchantments/dark-nock.md`
- `✅-alexs-caves-continued/enchantments/dazing-sweep.md`
- `✅-alexs-caves-continued/enchantments/double-stab.md`
- `✅-alexs-caves-continued/enchantments/energy-efficiency.md`
- `✅-alexs-caves-continued/enchantments/enveloping-bubble.md`
- `✅-alexs-caves-continued/enchantments/explosive-flavor.md`
- `✅-alexs-caves-continued/enchantments/far-flung.md`
- `✅-alexs-caves-continued/enchantments/ferrous-haste.md`
- `✅-alexs-caves-continued/enchantments/field-extension.md`
- `✅-alexs-caves-continued/enchantments/flinging.md`
- `✅-alexs-caves-continued/enchantments/heavy-slam.md`
- `✅-alexs-caves-continued/enchantments/humungous-hex.md`
- `✅-alexs-caves-continued/enchantments/impending-stab.md`
- `✅-alexs-caves-continued/enchantments/lasting-morale.md`
- `✅-alexs-caves-continued/enchantments/multiple-mint.md`
- `✅-alexs-caves-continued/enchantments/peppermint-punting.md`
- `✅-alexs-caves-continued/enchantments/relentless-darkness.md`
- `✅-alexs-caves-continued/enchantments/sated-blade.md`
- `✅-alexs-caves-continued/enchantments/seapairing.md`
- `✅-alexs-caves-continued/enchantments/shaded-respite.md`
- `✅-alexs-caves-continued/enchantments/sharp-cane.md`
- `✅-alexs-caves-continued/enchantments/solar.md`
- `✅-alexs-caves-continued/enchantments/spell-lasting.md`
- `✅-alexs-caves-continued/enchantments/straight-hook.md`
- `✅-alexs-caves-continued/enchantments/swiftwood.md`
- `✅-alexs-caves-continued/enchantments/targeted-ricochet.md`
- `✅-alexs-caves-continued/enchantments/taxing-bellow.md`
- `✅-alexs-caves-continued/enchantments/triple-splash.md`
- `✅-alexs-caves-continued/enchantments/triple-split.md`
- `✅-alexs-caves-continued/enchantments/tsunami.md`
- `✅-alexs-caves-continued/enchantments/twilight-perfection.md`
- `✅-alexs-caves-continued/equipment/limestone-spear.md`
- `✅-alexs-caves-continued/items/chocolate-ice-cream-scoop.md`
- `✅-alexs-caves-continued/items/cinder-brick.md`
- `✅-alexs-caves-continued/items/cloak-of-darkness.md`
- `✅-alexs-caves-continued/items/darkened-apple.md`
- `✅-alexs-caves-continued/items/depth-charge.md`
- `✅-alexs-caves-continued/items/gazing-pearl.md`
- `✅-alexs-caves-continued/items/glow-ink-bomb.md`
- `✅-alexs-caves-continued/items/gossamer-worm-bucket.md`
- `✅-alexs-caves-continued/items/hazmat-boots.md`
- `✅-alexs-caves-continued/items/hazmat-chestplate.md`
- `✅-alexs-caves-continued/items/hazmat-leggings.md`
- `✅-alexs-caves-continued/items/hazmat-mask.md`
- `✅-alexs-caves-continued/items/holocoder.md`
- `✅-alexs-caves-continued/items/hot-chocolate-bottle.md`
- `✅-alexs-caves-continued/items/ink-bomb.md`
- `✅-alexs-caves-continued/items/marine-snow.md`
- `✅-alexs-caves-continued/items/primordial-helmet.md`
- `✅-alexs-caves-continued/items/primordial-pants.md`
- `✅-alexs-caves-continued/items/primordial-soup.md`
- `✅-alexs-caves-continued/items/primordial-tunic.md`
- `✅-alexs-caves-continued/items/quarry-smasher.md`
- `✅-alexs-caves-continued/items/rainbounce-boots.md`
- `✅-alexs-caves-continued/items/remote-detonator.md`
- `✅-alexs-caves-continued/items/resistor-shield.md`
- `✅-alexs-caves-continued/items/sweetberry-ice-cream-scoop.md`
- `✅-alexs-caves-continued/items/vanilla-ice-cream-scoop.md`
- `✅-alexs-caves-continued/systems/item-registry.md`
