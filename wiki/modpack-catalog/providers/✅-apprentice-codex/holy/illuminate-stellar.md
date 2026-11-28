# Illuminate Stellar

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:illuminate_stellar` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IlluminateStellarStarEntity` é `Projectile`/`AntiMagicSusceptible`; staff, model e renderer pertencem à raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `LEGENDARY` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `0.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=80`, `manaCostPerLevel=80`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.illuminatestellar.IlluminateStellar` |
| Auxiliares da mesma raiz | `IlluminateStellarStarEntity`, `IlluminateStellarStaff`, `IlluminateStellarStaffModel`, `DamageTypes.ILLUMINATE_STELLAR`, `SoundRegistry.STELLAR_FIRE/STELLAR_LAUNCH` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("illuminate_stellar", IlluminateStellar::new)` |
| Config | `LEGENDARY`, nível 1, cooldown `0.0`, `HOLY_RESOURCE`, `INSTANT`, `setAllowCrafting(false)`, `allowLooting()=false` |
| Coeficientes | <init>: `baseSpellPower=100`, `spellPowerPerLevel=50`, `baseManaCost=80`, `manaCostPerLevel=80`, `castTime=0` |
| Dano | `2.0F * getSpellPower / 100 * damageMultiplier(ILLUMINATE_STELLAR)`; multiplicador default declarado `1.0`, faixa `[0.1,10.0]` |
| Estrelas | `MIN_STAR_COUNT=3`, `MAX_STAR_COUNT=4`, `TOTAL_YAW_SPREAD_DEGREES=120.0F`, offsets aleatórios de yaw/pitch `±10.0F` |
| Fallback | `FALLBACK_LOOK_RANGE=64.0`, `FALLBACK_LOOK_BOX_WIDTH=2.0`, `RaycastTools.raycastFromEye` e `CombatTools.isValidCombatTarget` |
| Spawn | distâncias `0.55`, `0.35`, `0.18`, `0.0` a partir de `eye + (0,-0.4,0)` com `makeSpawnCheckAabb` |
| Fases | `DRIFT` `20–25` ticks com `0.18*(1-progress)^2`; `WAIT` `10–15` ticks; `LAUNCH` até `60` ticks a `1.48` bloco/tick |
| Busca | `SEARCH_RANGE=32.0`, `SEARCH_HALF_WIDTH=16.0`, `SEARCH_HALF_HEIGHT=16.0` |
| Impacto | `DamageTypes.ILLUMINATE_STELLAR` e `KnockbackTypes.DEFAULT`; `IMPACT_RHOMBUS_COUNT=10`, `IMPACT_SPARK_COUNT=18` |

Bytecode principal: scratch/holy6_evidence/javap1011_holy6.txt (`javap -classpath <JAR> -p -s -c`, 43 classes, 809.552 bytes, EXIT=0, SHA-256 `AE1AD1AD6FEF26DF2180D4347F3A1857839BC3DB4367ACD62796A88061BF46A8`, SHA-1 `0D471FA494EA290D3371086D30FD10380046C4F0`). Bytecode auxiliar: scratch/holy6_evidence/javap1011_holy6_aux.txt (`javap -classpath <JAR> -p -s -c`, 13 classes, 423.389 bytes, EXIT=0, SHA-256 `CBA936B80D02013550229D851BBD12808472BC9A3DB69354D86B113CB69631FC`, SHA-1 `299508128DF82ECFE8F65379DCBDB2C54B11CF1D`). Configuração: scratch/holy6_evidence/javap1011_holy6_config.txt e `javap1011_holy6_config3.txt` (EXIT=0; SHA-256 `8A2FBC2C8C0D4C53452E782C7B3F918A7CD5216CE872E54B6FF79D984E298BB3` e `E6367E6BE468B1B9E46EE792FA3D1478DF0A5A334418C470E3FCE225FC5DE100`). Wiring: scratch/holy6_evidence/javap1011_holy6_wiring.txt (`javap ... -p -s -c`, 256.747 bytes, EXIT=0, SHA-256 `AA7F43F534BEC905AB47D88E7E52048E23B04F424BA52BBBBDCB527E2A9D1242`) e `javap1011_holy6_mixin_v.txt` (`javap ... -p -s -c -v`, 102.475 bytes, EXIT=0, SHA-256 `6A212BE5054C333AAE47814C63F9FC4D4AFBF67AB17858BC16AA5DCC73B01313`). Decompilação de apoio: scratch/holy6_sources.txt (29 fontes Vineflower 1.12.0 das seis raízes e auxiliares, 4.604 linhas, 210.099 bytes, EXIT=0, SHA-256 `01625857F5A416DFC683F8A03AA57C31DECA93097C02BDEF794FF4F00EDC134F`, SHA-1 `689DF3860239D834DC6E76A96EB13F22D7ADEC9C`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` chama `spawnStars` somente fora do cliente e então `super.onCast`.
2. `spawnStars` cria `level.random.nextInt(2)+3` estrelas; `computeYawOffset` distribui `-60°..+60°` e adiciona ruído `±10°`; `computePitchOffset` adiciona ruído `±10°`.
3. `findFallbackTarget` faz raycast de `64.0` blocos com largura `2.0`, resolve `resolutePartEntity` e valida o alvo contra o caster.
4. Cada estrela é posicionada no primeiro ponto livre entre as distâncias `0.55/0.35/0.18/0.0`, recebe dano, perfil de drift e alvo de fallback.
5. No servidor, `tickServer` alterna `DRIFT → WAIT → LAUNCH`; se não houver alvo nem fallback válidos, `triggerImpactAndDiscard()`.
6. `onHitEntity` exige `isValidCombatTarget`, cria `DamageSource` com `DamageTypes.ILLUMINATE_STELLAR`, aplica `CombatTools.applySpellDamage` com `KnockbackTypes.DEFAULT` e descarta a estrela.
7. `onHitBlock` e `onAntiMagic` também acionam `triggerImpactAndDiscard`; o evento cliente `61` apenas reproduz o burst.
8. NBT grava dano, fase, durações/contadores, flags de impacto e direções de drift/launch.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | Entidade em colisão direta com a estrela na fase `LAUNCH` ou alvo de fallback escolhido no launch |
| Filtro | `CombatTools.isValidCombatTarget`, `entity != owner`, `canHitEntity` restrito à fase `2` |
| Geometria de busca | volume de `32.0` blocos com meia-largura/altura `16.0`/`16.0`; raycast de fallback `64.0/2.0` |
| Hitbox/spawn | `makeSpawnCheckAabb` em quatro distâncias candidatas; sem hitbox de dano persistente |
| Dano | `2*power/100*multiplier` por estrela, tipo `DamageTypes.ILLUMINATE_STELLAR`, knockback padrão |
| Tempo | drift `20–25`, wait `10–15`, launch até `60` ticks |
| Persistência | NBT da entidade; impacto visual não é nova entidade lógica |

## 5. Resultado

- Cada estrela entrega seu próprio dano em uma colisão; não há aplicação simultânea em área verificada.
- O multiplicador é produzido por config declarada (`1.0`, `[0.1,10.0]`); o valor instalado permanece `NÃO VERIFICADO`.
- `MAX_INTERPOLATED_LAUNCH_SPARKS=6`, `RHOMBUS_WHITEN_TICKS=4` e `SPARK_WHITEN_TICKS=10` são parâmetros de apresentação.
- Sem status, cura ou invocação persistente (`N/A` com justificativa: as estrelas são descartadas no impacto).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 50*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano por estrela | `2*power/100*ILLUMINATE_STELLAR`; multiplicador efetivo **NÃO VERIFICADO** |
| Mana | `80 + 80*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `0.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `0` ticks, coerente com `CastType.INSTANT` |
| Velocidade | drift inicial `0.18` decrescente; launch `1.48` blocos/tick |
| Contagem | 3–4 estrelas; spread total `120°` com ruído `±10°` |

## 7. Possibilidades de perks

- **A — atributo nativo:** dano responde a `getSpellPower` e a `DamageMultiplierKey.ILLUMINATE_STELLAR`; multiplicador instalado não verificado.
- **B — evento verificado:** `onHitBlock`/`onAntiMagic` apenas descartam a estrela; não expõem mutador de parâmetros.
- **C — adapter condicionado:** mudar contagem, spread, velocidade ou busca exigiria substituir a raiz e a entidade com risco de duplicar estrelas. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura para transformar as estrelas em AOE persistente ou alterar o dano sem mexer em runtime/config. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast instantâneo → 3–4 estrelas em leque 120° → drift 20–25 ticks → wait 10–15 ticks → launch 1.48 com busca 32 → impacto ILLUMINATE_STELLAR e descarte`.

## 9. Concepção de nova magia

Assinatura ocupada: salva de estrelas em leque com atraso de drift/espera e impacto de dano único por estrela. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `LEGENDARY/1/0.0`, `HOLY_RESOURCE`, `INSTANT`, `100/50/80/80/0`, dano `2*power/100*multiplier`, contagem 3–4, spread `120±10`, fallback `64/2`, spawn `0.55/0.35/0.18/0.0`, fases `20–25/10–15/60`, velocidade `0.18/1.48`, busca `32/16/16`, tipo de dano e NBT confirmados no artefato 1.0.1.1.
- ✅ multiplicador default `1.0` e faixa `[0.1,10.0]` confirmados como declaração de config; valor instalado não verificado.
- ⚠️ RHOMBUS/SPARK/IMPACT counts são apresentação, não dano adicional.
- ⚠️ cooldown, mana, nível, poder efetivo e comportamento de mira permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, PvP, colisão real ou anti-magia.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: salva de estrelas em leque com atraso de drift/espera e impacto de dano único por estrela. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
