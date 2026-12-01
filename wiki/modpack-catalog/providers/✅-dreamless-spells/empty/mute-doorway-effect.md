# Mute / Doorway Effect

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.1.9.md) ([run #38302406303](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38302406303)). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.1.9-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID runtime: `dreamless_spells:doorway_effect`
- classe: `MuteSpell`
- escola: Empty (`dreamless_spells:empty`)
- rarity: Legendary
- níveis: 1–5
- cast: LONG
- cast time base: 60 ticks = 3 s
- mana: 0
- cooldown: 10 s
- target range: 32
- target-area visual: raio 3
- neutral spell power: 5 / 10 / 15 / 20 / 25

## Gate

Exige `dreamless_spells:emptied` no caster antes do cast.

## Descrição provider

O guide de `doorway_effect` diz que o alvo esquece por um instante o que iria lançar. O changelog de 1.1.8 registra que “Doorway effect changed to mute”.

## Efeito

A spell aplica `dreamless_spells:mute` ao LivingEntity alvo.

O settlement real do bloqueio ocorre em `ServerEvents#onPlayerCastEvent`, subscriber de `SpellPreCastEvent`:

1. se a entidade que tenta castar é `ServerPlayer`;
2. e possui Mute;
3. o evento é cancelado;
4. o player recebe `I can't seem to cast this` e um som de fire extinguish.

Assim, enquanto Mute estiver ativo, o handler bloqueia casts independentemente da escola/spell.

O handler só executa o cancelamento para `ServerPlayer`; um mob/non-player caster com o MobEffect não é bloqueado por esse código.

## Divergência crítica de duração

Tooltip (`getUniqueInfo`):

`spellPower × 5 ticks`

Neutralmente:

- nível 1: 25 ticks = 1.25 s;
- nível 2: 50 = 2.5 s;
- nível 3: 75 = 3.75 s;
- nível 4: 100 = 5 s;
- nível 5: 125 = 6.25 s.

Settlement:

`(int)(spellPower × 0.1)`

Neutralmente:

- nível 1: 0 tick;
- nível 2: 1 tick;
- nível 3: 1 tick;
- nível 4: 2 ticks;
- nível 5: 2 ticks.

O comportamento esperado pelo guide e o comportamento estático do source divergem fortemente.

## Registry/lang mismatch

O `ResourceLocation` é `dreamless_spells:doorway_effect`, então Iron's deriva o component name `spell.dreamless_spells.doorway_effect`.

O lang 1.1.9 possui `spell.dreamless_spells.mute = Mute`, mas não a chave de nome `spell.dreamless_spells.doorway_effect`. Existe apenas `spell.dreamless_spells.doorway_effect.guide`.

Resultado player-facing: **QA obrigatório**; não renomear o ID runtime.

## Obtenção

Crafting permitido por default e escola Empty lootável por default. Empty Gem é focus. Cast em survival depende de `Emptied` e, portanto, da progressão Empty documentada em `PROGRESSION.md`.

## Authority / exactly-once

Authority de status = `DSSEffects.MUTE_EFFECT`.

Authority de bloqueio = cancellation do `SpellPreCastEvent` no `ServerEvents` do provider.

Black Arcana não deve cancelar o mesmo cast novamente, nem aplicar um segundo silêncio. Para perks/progressão, observar cast falho/sucesso em uma camada que não altere settlement.

## QA

- nome exibido da spell;
- duração exata níveis 1–5;
- cancelamento de spells de todas as escolas;
- comportamento em mobs caster;
- se 0-tick no nível 1 produz qualquer janela de cancelamento;
- interação com Counterspell e outros sistemas de cancelamento.

## Atualização de ABI exata 1.1.9 — 27/10/2026

A [auditoria do JAR físico dreamless_spells-1.1.9.jar](../EXACT-1.1.9-SPELL-CAST-AND-COUNTERSPELL-ABI-20261027.md) (SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`, run [#40499150605](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40499150605)) confirmou estas relações de código **sem importar corpos de método**:

O classfile `MuteSpell` confirma `onCast` referenciando `getDuration`, `getAmplifier`, `DSSEffects.MUTE_EFFECT` e `LivingEntity.addEffect`; `checkPreCastConditions` referencia `DSSEffects.EMPTIED_EFFECT`. O método binário `ServerEvents.onPlayerCastEvent` referencia `DSSEffects.MUTE_EFFECT` e `SpellPreCastEvent.setCanceled`. Isso **não** demonstra que todo cast seja cancelado ou que o cast já negado tenha sido cobrado; condição de player, duração, ordem e feedback aguardam teste.

**Status histórico (27/10/2026):** `EXACT_BINARY_METHOD_REFERENCES` (estático) · `SOURCE_ALIGNED_NUMBERS_NOT_BINARY_PROVEN` · `physical_qa=NOT_TESTED` · `mutating_hook=NOT_VERIFIED`. Registro mantido apenas como histórico do probe de ABI; superado pela leitura de bytecode abaixo.

## Certificação de contrato técnico estático — 29/11/2026

Fonte: [dossiê de bytecode 1.1.9](../EXACT-1.1.9-BYTECODE-SPELL-CONTRACTS.md), lido do JAR `dreamless_spells-1.1.9.jar` (443.506 bytes; SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`; SHA-256 `0bba022b47c2a2c1fda896fb3c68e34f23364ef987970e0a29c87eb3b8162f47`) com `javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.spells.empty.MuteSpell` e `javap -classpath $jar -p -v net.Iceforkkk.DreamlessAditions.events.ServerEvents`.

- **Configuração comprovada:** `ResourceLocation("dreamless_spells","doorway_effect")` (offsets 4–12), `LEGENDARY`, escola `DSSSchoolRegistry.EMPTY_RESOURCE`, `maxLevel=5`, `cooldownSeconds=10.0`, `manaCostPerLevel=0`, `baseSpellPower=5`, `spellPowerPerLevel=5`, `castTime=60`, `baseManaCost=0` (15–74).
- **Gate comprovado:** o mesmo de Drained/Dullard — `DSSEffects.EMPTIED_EFFECT`, magnitude visual `3.0f` e `TargetedTargetAreaCastData` (offsets 0–184).
- **Settlement comprovado:** `onCast` aplica `MUTE_EFFECT` via `getDuration`/`getAmplifier` e encadeia `AbstractSpell.onCast` (offsets 100–136). `getDuration = (int)(power * 0.1d)`, `getAmplifier = 1` fixo e tooltip `power * 5.0f`; o drift 0/1/1/2/2 ticks vs. 1,25–6,25 s é literal do bytecode.
- **Consumidor ativo comprovado:** `ServerEvents` carrega `@EventBusSubscriber` na classe e `@SubscribeEvent` no método (`javap -v`). `onPlayerCastEvent` lê entidade/spell, exige `ServerPlayer`, `!level.isClientSide()` e `hasEffect(MUTE_EFFECT)`, chama `setCanceled(true)` (offsets 0–51), envia action bar `display.dreamless_spells.doorway_effect_spell_forgotten` com cor `15949663` e toca `FIRE_EXTINGUISH` em `PLAYERS` `0.5/1.0` (54–137). O `getDuration` lido no offset 62 é armazenado, mas não altera o cancelamento.
- **Fronteira:** cancelamento em runtime, janela de 0 tick, mobs casters, custo já debitado quando cancelado, config efetiva e QA física permanecem `NOT_VERIFIED`/`NOT_TESTED`. `MuteEfftect` é HARMFUL, cor `3755355` e não declara modifiers; nenhum hook mutador homologado.

**Status final:** ✅ `COMPLETE_PERK_READY` somente como contrato técnico estático; `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
