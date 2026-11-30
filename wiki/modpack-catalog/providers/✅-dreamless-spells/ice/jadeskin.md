# Jadeskin

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.1.9.md) ([run #38302406303](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38302406303)). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.1.9-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `dreamless_spells:jadeskin`
- escola: Ice (`irons_spellbooks:ice`)
- rarity: Legendary
- níveis: 1–3
- cast: INSTANT
- mana neutra: 150 / 230 / 310
- cooldown: 60 s
- neutral spell power: 5 / 10 / 15
- duração neutra: 200 / 400 / 600 ticks = 10 / 20 / 30 s

## Descrição provider

O lang 1.1.9 descreve Jadeskin como um aumento forte de Ice Spell Power, Attack Speed e Attack Damage.

## Efeito

No cast, aplica `dreamless_spells:jadeskin` ao próprio caster com:

- duração = `spellPower × 40` ticks;
- amplifier = `spellLevel - 1`.

O MobEffect declara três attribute modifiers:

- Attack Damage: `+0.5 ADD_MULTIPLIED_BASE`;
- Ice Spell Power: `+0.12 ADD_MULTIPLIED_BASE`;
- Attack Speed: `+1.0 ADD_VALUE`.

Com o scaling padrão de MobEffect por amplifier, os modifiers nominais por nível são:

| Nível | Attack Damage | Ice Spell Power | Attack Speed |
|---:|---:|---:|---:|
| 1 | +50% base | +12% base | +1 |
| 2 | +100% base | +24% base | +2 |
| 3 | +150% base | +36% base | +3 |

Os valores finais dependem da ordem/combinação com outros attribute modifiers do pack.

## Obtenção

Jadeskin usa a escola Ice do Iron's, não Empty. Não exige `Emptied`.

Seu `DefaultConfig` mantém `allowCrafting=true`. Como Ice é escola lootável e Jadeskin não sobrescreve `allowLooting`, ela é elegível aos pipelines padrão que selecionam spells Ice e a pools genéricas de spells do Iron's.

Fonte garantida criada pelo próprio Dreamless: **NÃO VERIFICADO**.

## Authority / dedup

Authority = `DSSEffects.JADESKIN_EFFECT` aplicado pelo `onCast` da spell. Não aplicar modifiers equivalentes uma segunda vez por perk/bridge.

## QA

- confirmar duração 10/20/30 s com caster neutro;
- medir stacking com outros boosts de Attack Damage/Ice Spell Power;
- confirmar aquisição por Scroll Forge e loot Ice no pack efetivo.

## Atualização de ABI exata 1.1.9 — 27/10/2026

A [auditoria do JAR físico dreamless_spells-1.1.9.jar](../EXACT-1.1.9-SPELL-CAST-AND-COUNTERSPELL-ABI-20261027.md) (SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`, run [#40499150605](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40499150605)) confirmou estas relações de código **sem importar corpos de método**:

O classfile `JadeskinSpell.onCast` referencia `DSSEffects.JADESKIN_EFFECT`, `LivingEntity.addEffect` e `AbstractSpell.onCast`. Isso confirma a superfície binária de aplicação de efeito, mas não os multiplicadores, duração em ticks, acúmulo de atributos nem sucesso de casts em servidor; os valores anteriores continuam baseados somente na fonte release-aligned.

**Status histórico (27/10/2026):** `EXACT_BINARY_METHOD_REFERENCES` (estático) · `SOURCE_ALIGNED_NUMBERS_NOT_BINARY_PROVEN` · `physical_qa=NOT_TESTED` · `mutating_hook=NOT_VERIFIED`. Registro mantido apenas como histórico do probe de ABI; superado pela leitura de bytecode abaixo.

## Certificação de contrato técnico estático — 29/11/2026

Fonte: [dossiê de bytecode 1.1.9](../EXACT-1.1.9-BYTECODE-SPELL-CONTRACTS.md), lido do JAR `dreamless_spells-1.1.9.jar` (443.506 bytes; SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`; SHA-256 `0bba022b47c2a2c1fda896fb3c68e34f23364ef987970e0a29c87eb3b8162f47`) com `javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.spells.ice.JadeskinSpell` e `javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.effect.DSSEffects`.

- **Configuração comprovada:** `dreamless_spells:jadeskin`, `LEGENDARY`, escola `SchoolRegistry.ICE_RESOURCE` (não Empty), `maxLevel=3`, `cooldownSeconds=60.0`, `manaCostPerLevel=80`, `baseSpellPower=5`, `spellPowerPerLevel=5`, `castTime=0` (INSTANT), `baseManaCost=150` (offsets 4–76). Mana neutra 150/230/310 é consequência direta de `baseManaCost + manaCostPerLevel*(level-1)`.
- **Settlement comprovado:** `onCast` aplica `JADESKIN_EFFECT` ao próprio caster (`aload_3`, offset 10) com duração `(int)(getSpellPower * 40.0f)`, amplifier `level-1`, `ambient=false`, `visible=false`, `showIcon=true` (offsets 1–27), seguido de `AbstractSpell.onCast` (31–39). Não há gate `EMPTIED_EFFECT`.
- **Modificadores literais:** `DSSEffects.lambda$static$0` registra `ATTACK_DAMAGE +0.5d ADD_MULTIPLIED_BASE`, `ICE_SPELL_POWER +0.11999999731779099d ADD_MULTIPLIED_BASE` e `ATTACK_SPEED +1.0d ADD_VALUE` (offsets 12–64). A tabela nominal por nível continua sendo inferência do modelo padrão de `MobEffect`, não medição em servidor.
- **Fronteira:** duração observada, combinação efetiva de atributos, aquisição/config efetiva e QA física permanecem `NOT_VERIFIED`/`NOT_TESTED`. Nenhum hook mutador homologado.

**Status final:** ✅ `COMPLETE_PERK_READY` somente como contrato técnico estático; `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
