# Dullard

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.1.9.md) ([run #38302406303](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38302406303)). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.1.9-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `dreamless_spells:dullard`
- escola: Empty (`dreamless_spells:empty`)
- rarity: Legendary
- níveis: 1–3
- cast: LONG
- cast time base: 30 ticks = 1.5 s
- mana: 0
- cooldown: 180 s
- target range: 32
- target-area visual: raio 3
- neutral spell power: 5 / 10 / 15

## Gate

Exige `dreamless_spells:emptied` no caster antes do cast.

## Descrição provider

`Reduces the target's spell power by 10% per level`.

## Settlement do source 1.1.9

Aplica `dreamless_spells:dullard` ao target.

O effect declara `irons_spellbooks:spell_power` com `-0.1 ADD_MULTIPLIED_TOTAL`.

Porém a spell retorna **amplifier 1 fixo** em todos os spell levels, em vez de `spellLevel - 1`.

Com o scaling padrão de MobEffect, o modifier esperado é aproximadamente -20% Spell Power para qualquer nível, se o efeito estiver ativo. Isso diverge do guide de -10% por nível.

## Divergência crítica de duração

`getUniqueInfo` mostra duração usando:

`spellPower × 10 ticks`

Com power neutro 5 / 10 / 15:

- 50 ticks = 2.5 s;
- 100 ticks = 5 s;
- 150 ticks = 7.5 s.

O settlement real chama:

`getDuration = (int)(spellPower × 0.1)`

Portanto neutralmente:

- nível 1: 0 tick;
- nível 2: 1 tick;
- nível 3: 1 tick.

Isso torna o comportamento efetivo drasticamente menor que o tooltip e pode fazer o nível 1 não produzir debuff observável.

## Obtenção

Crafting permitido por default e escola Empty lootável por default. Empty Gem é focus. Uso prático exige `Emptied`; ver `PROGRESSION.md` para o blocker da Empty Rune.

## Authority / dedup

Authority = `DSSEffects.DULLARD_EFFECT`. Não criar debuff paralelo de Spell Power para “compensar” a duração/escala aparentemente quebrada; qualquer correção exige decisão explícita de compat/provider.

## QA

- medir duração em ticks níveis 1–3;
- medir Spell Power antes/depois para confirmar amplifier 1;
- confirmar se nível 1 chega a adicionar o effect;
- testar cast em player/mob target e party/friendly semantics do targeting base.

## Atualização de ABI exata 1.1.9 — 27/10/2026

A [auditoria do JAR físico dreamless_spells-1.1.9.jar](../EXACT-1.1.9-SPELL-CAST-AND-COUNTERSPELL-ABI-20261027.md) (SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`, run [#40499150605](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40499150605)) confirmou estas relações de código **sem importar corpos de método**:

O classfile `DullardSpell` comprova `getDuration` e `getAmplifier`, invocados por `onCast` junto com `DSSEffects.DULLARD_EFFECT`, `TargetEntityCastData.getTarget` e `LivingEntity.addEffect`. `checkPreCastConditions` referencia `DSSEffects.EMPTIED_EFFECT`. Este probe não extraiu os operandos e a fórmula de duração/amplificação; o drift documentado permanece source-aligned e sujeito a QA.

**Status histórico (27/10/2026):** `EXACT_BINARY_METHOD_REFERENCES` (estático) · `SOURCE_ALIGNED_NUMBERS_NOT_BINARY_PROVEN` · `physical_qa=NOT_TESTED` · `mutating_hook=NOT_VERIFIED`. Registro mantido apenas como histórico do probe de ABI; superado pela leitura de bytecode abaixo.

## Certificação de contrato técnico estático — 29/11/2026

Fonte: [dossiê de bytecode 1.1.9](../EXACT-1.1.9-BYTECODE-SPELL-CONTRACTS.md), lido do JAR `dreamless_spells-1.1.9.jar` (443.506 bytes; SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`; SHA-256 `0bba022b47c2a2c1fda896fb3c68e34f23364ef987970e0a29c87eb3b8162f47`) com `javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.spells.empty.DullardSpell`.

- **Configuração comprovada:** `dreamless_spells:dullard`, `LEGENDARY`, escola `DSSSchoolRegistry.EMPTY_RESOURCE`, `maxLevel=3`, `cooldownSeconds=180.0`, `manaCostPerLevel=0`, `baseSpellPower=5`, `spellPowerPerLevel=5`, `castTime=30`, `baseManaCost=0` (offsets 4–74).
- **Gate comprovado:** o mesmo de Drained — `DSSEffects.EMPTIED_EFFECT`, `preCastTargetHelper(...,32,0.35f)`, magnitude visual `3.0f`, `TargetedTargetAreaCastData` (offsets 0–184).
- **Settlement comprovado:** `onCast` revalida `EMPTIED_EFFECT`, resolve o alvo de `TargetEntityCastData` e aplica `DULLARD_EFFECT` via `new MobEffectInstance(holder, getDuration(level,caster), getAmplifier(level,caster))` (offsets 100–127), seguido de `AbstractSpell.onCast` (128–136).
- **Fórmulas literais:** `getDuration = (int)((double)getSpellPower(level,entity) * 0.1d)` (0–12), `getAmplifier = 1` fixo (0–1) e tooltip `getSpellPower * 10.0f` (offset 14). O drift 2,5/5/7,5 s vs. 0/1/1 ticks é propriedade do bytecode, não previsão de servidor. O modificador é `SPELL_POWER -0.10000000149011612 ADD_MULTIPLIED_TOTAL`.
- **Fronteira:** duração observada, efeito aceito em servidor, aquisição de `Emptied`, config efetiva e QA física permanecem `NOT_VERIFIED`/`NOT_TESTED`. Nenhum hook mutador homologado.

**Status final:** ✅ `COMPLETE_PERK_READY` somente como contrato técnico estático; `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
