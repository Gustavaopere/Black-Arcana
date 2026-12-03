# Wind Blade

**⚠️ Verificação do publisher 2026-10-13:** `aero_additions:wind_blade` e sua classe foram confirmados por `javap` no JAR oficial CurseForge 1.2.8, [Java21 #38431639191](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38431639191). O SHA-1 do arquivo físico instalado **não foi comprovado** (dado histórico de 35 dígitos inválido): esta ficha segue `COUNTED_SOURCE_PINNED`, não `COUNTED_EXACT`; já contabilizada, **+0**. [Provenance/gate](../EXACT-PUBLISHER-SPELLS-1.2.8-PHYSICAL-SHA-BLOCKED.md). Runtime, aquisição e config ⚠️.


- Provider: **SnackPirate's Aeromancy Additions** (`aero_additions`)
- Version: `1.2.8`
- Registry id: `aero_additions:wind_blade`
- Registered class: `WindBladeSpell`
- Provider school: `aero_additions:wind`
- Host registry: **Iron's SpellRegistry**
- Semantic state: `COUNTED_SOURCE_PINNED`
- Strict contribution: `1`

## Identidade semântica

Spell provider-owned ativo no `AASpells` do source pin 1.2.8. A identidade é contada pelo registro ativo do provider, não por nomes de classes, entities, effects ou assets auxiliares.

## Registration evidence

O source pin contém uma chamada ativa `registerSpell(new WindBladeSpell())` para esta identidade. O provider registry é ligado ao event bus sem branch provider-side de configuração que remova este registro.


## Evidence boundary

Estado documental: `documentary=SOURCE_PINNED`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; identidade instalada **NOT_VERIFIED**; certificação **0**. [Contrato comum](../SOURCE-CONTRACTS-1.2.8.md) · [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.8.json) · [fechamento](../SOURCE-CATALOG-CLOSURE-1.2.8.md).

Esta ficha fecha ID, classe registrada, ownership, escola Wind e estado semântico source-pinned. Mecânica quantitativa, custo, cooldown, acquisition settlement, networking, compatibilidade e comportamento no modpack físico permanecem QA separado quando não explicitamente fechados pelo dossiê.

Source: `../EXACT-1.2.8-SPELL-INVENTORY.md`.

## Engenharia causal para perks — 17/10/2026

**Identidade:** mod ID `aero_additions`, versão `1.2.8`, source fixo `snackerpirater/aero-additions@ae282b32d25ad76ef8d01c637ec05566a767ae4c`. **⚠️ COUNTED_SOURCE_PINNED**: dez registros confirmados em JAR oficial de publicação ([Java 21 #38431639191](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38431639191)), mas SHA-1 do JAR *instalado* na modlist histórica é inválido/incompleto (35 dígitos); **NÃO** promover a COUNTED_EXACT instalada. JAR publisher `aero_additions-1.2.8.jar` SHA-1 `dee32c9fa84a9b3796e39846608f8f77591ea56f`. Todos os números abaixo vêm do source, não de configuração efetiva/QA físico. Iron's governa casting, mana/cooldown; Aero Additions governa efeitos; RPG Skill Tree somente progressão/perks por contrato real.

**Raiz `aero_additions:wind_blade` — Wind Blade.** Source-only; dados de domínio, raio, alvo e duração são mensurados conforme os métodos abaixo, quando aplicáveis.

Os pares **base/per-level** abaixo são campos literais entregues a `AbstractSpell`; não significam `base + per-level×level`. Avaliação de nível, atributos/config e custo/cooldown efetivo pertencem ao host.

| Eixo | Observação fonte-fixada | Mutabilidade por perk |
|---|---|---|
| Cast/stats | INSTANT, nível 1–10, cooldown 1s, castTime 0, mana base/per-level **10/2**, power base/per-level **12/1**; getDamage=0.5×getSpellPower. | Não confundir power com dano final ao tocar target. |
| Spawn/física | Cria um WindBladeProjectile por cast a altura ocular corrigida pelo bounding box, owner caster; shoot(lookAngle), getSpeed=1.75 e setNoGravity(true). | SEM_HOOK_SEGURO para tamanho/velocidade/range por caster. |
| Dano/impacto | WindBladeProjectile.onHitEntity tenta knockback de intensidade `getDamage` em LivingEntity **antes** de DamageSources.applyDamage(..., getDamage, spell.getDamageSource(projectile,owner)), sem checar sucesso do dano; descarta depois de hit. | Knockback é consequência separada do damage settlement; Mastery de hit só se dano confirmado. |
| Bloco/owner | onHitBlock descarta; source de dano vem `AASpells.WIND_BLADE`, não vanilla wind charge; hitbox/tempo max dependem de AbstractMagicProjectile do Iron's. | Owner e spawn probados em source, gameplay host pendente. |

**Localizadores:** [WindBladeSpell.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/spells/wind_blade/WindBladeSpell.java#L25-L70) · [WindBladeProjectile.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/spells/wind_blade/WindBladeProjectile.java#L46-L80).

**QA pendente e fail-closed:** QA cancelamento damage mantendo knockback, PvP allies, collision, anti-magic, no gravity e origem de DamageType. Os valores são defaults ou constantes, não provas de execução em servidor/cliente. **+0 novas magias; +0 adapters aprovados.**

## Contratos de suporte — 28/10/2026

Registro ativo e vínculo ao event bus: [AASpells.java L53–78](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/spells/AASpells.java#L53-L78). Consumidores documentados: [projétil](../entities/wind-blade.md). Auxiliares não criam raízes adicionais: esta ficha preserva contribuição estrita **1**, enriquecimento **+0**.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⚠️ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Classe(s), método(s), registry IDs e construtores provados no JAR SHA-exato 1.2.8. | [Dossiê bytecode](../EXACT-1.2.8-SPELLS-BYTECODE-CONTRACTS.md) §1–4 |
| Comportamento | Ativação, canalização, recast, projétil ou efeito documentados no bytecode original. | Ficha acima e [dossiê](../EXACT-1.2.8-SPELLS-BYTECODE-CONTRACTS.md) |
| Parâmetros e escala | Coeficientes exatos de power, nível, raio, arc, duração, dano e cooldown. | Ficha acima e [dossiê](../EXACT-1.2.8-SPELLS-BYTECODE-CONTRACTS.md) |
| Alvo, área, duração | Seleção AABB/raycast, contagem de alvos, gravidade, BFS e aplicação de status. | Ficha acima e [dossiê](../EXACT-1.2.8-SPELLS-BYTECODE-CONTRACTS.md) |
| Custos e aprendizagem | Mana, cast time e cooldown governados pelo Iron's Spellbooks, sem duplicação. | Ficha acima e [dossiê](../EXACT-1.2.8-SPELLS-BYTECODE-CONTRACTS.md) |
| Integração e autoridade | Ownership no `AASpells`, deflexão, tags, eventos e dependência de host. | Ficha acima e [dossiê](../EXACT-1.2.8-SPELLS-BYTECODE-CONTRACTS.md) |
| Grau de validação | Bytecode e ZIP SHA-exatos; runtime, config efetiva e QA pendentes. | [Dossiê](../EXACT-1.2.8-SPELLS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
