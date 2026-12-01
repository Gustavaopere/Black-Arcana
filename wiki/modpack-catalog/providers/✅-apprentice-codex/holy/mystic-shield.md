# Mystic Shield

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:mystic_shield` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — a classe não declara interface adicional; defesa e reflexo pertencem à mesma raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `15.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=15`, `manaCostPerLevel=3`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.mysticshield.MysticShield` |
| Auxiliares da mesma raiz | `MysticShieldDefenseEvent`, `MysticShieldShieldEntity`, `MysticShieldProjectileEntity`, `EntityRegistry.MYSTIC_SHIELD_SHIELD`, `EntityRegistry.MYSTIC_SHIELD_PROJECTILE`, `DamageTypes.MYSTIC_SHIELD`, `DamageMultiplierKey.MYSTIC_SHIELD`, `ProtectionSpellSupporter` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("mystic_shield", MysticShield::new)` |
| Config | `RARE`, nível 3, cooldown `15.0`, `HOLY_RESOURCE`, `CastType.CONTINUOUS` |
| Construtor | `baseSpellPower=50`, `spellPowerPerLevel=25`, `baseManaCost=15`, `manaCostPerLevel=3`, `castTime=200` |
| Áudio | início `SoundRegistry.MYSTIC_SHIELD_DEPLOY`; fim `Optional.empty()` |
| Multiplicador | `getReflectDamageMultiplier = getSpellPower/100 * ApprenticeCodexServerConfig.damageMultiplier(MYSTIC_SHIELD)`, dobrado se `ProtectionSpellSupporter.isEquippedBy(caster)` |
| Escudo | `MysticShieldDefenseEvent.spawnShieldEntity`: reusa escudo ativo com `snapToOwner()`; caso contrário cria entidade e grava `ApprenticeCodexMysticShieldEntityId` no PDC |
| Defesa | `onLivingAttack(LivingIncomingDamageEvent)`: cancela dano frontal, acumula em `ApprenticeCodexMysticShieldAccumulatedDamage`, descarta projétil direto e toca `MYSTIC_SHIELD_BLOCK` |
| Liberação | `releaseStoredDamage`: `fadeStoredShieldEntity`, consome a flag `ApprenticeCodexMysticShieldCounterspellInterrupted`, zera o ledger e dispara o projétil se o dano restante for positivo |

Bytecode principal: scratch/holy5_evidence/javap1011_holy5.txt (`javap -classpath <JAR> -p -s -c`, 85 classes, 1.956.829 bytes, EXIT=0, SHA-256 `054398E7450EC63C0B7F8B6CCA6973F0A55658D758A227FEE2B9B7B85963C7EB`). Decompilação de apoio: scratch/holy5_sources.txt (55 fontes Vineflower 1.12.0, 480.288 bytes, EXIT=0, SHA-256 `53C0F1D93895026DB5F938107D7B29E56F3A254902C8272BC932DD6001A985FE`; ferramenta SHA-256 `1DFCFE974395734FA467CE620661C7623D05BA83670DE0529B1FBD63FF548B9D`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` só age no servidor: se `spawnShieldEntity` retornar `true`, `resetStoredDamage` remove o dano acumulado e os cooldowns por fonte; depois chama `super.onCast`.
2. Durante o cast, `getActiveMysticShield` exige `MagicData.isCasting()` e `getCastingSpellId()` igual a `mystic_shield`; nível efetivo é `max(1, getCastingSpellLevel())`.
3. `onServerCastComplete` sempre chama `releaseStoredDamage(level, spellLevel, entity, cancelled)`, independentemente de `cancelled`.
4. Se a flag de contrafeitiço estiver ativa, o dano acumulado é descartado sem projétil; caso contrário, `damage = accumulated * getReflectDamageMultiplier`.
5. O projétil nasce em `eye + 0.6*look + (0,-0.15,0)`, recebe `setDamage(damage)` e `shoot(direction)`, com `addFreshEntity` como gate de aceitação.
6. `MysticShieldShieldEntity.tick` mantém o escudo preso ao dono e, ao entrar em fade, descarta após `4` ticks no servidor.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Dano de entrada | Cancelado somente se `isFromFront`: dot do vetor horizontal de origem com a facing do defensor `>= 0.25` |
| Direção inválida | `isUsableDirection` usa `lengthSqr()>1.0E-6`; origem não utilizável não bloqueia |
| Acumulação | Uma fonte com chave não vazia só entra no ledger a cada `10` ticks (`now-lastTick < 10`); chave vazia sempre acumula |
| Area | N/A — justificativa: defesa é por evento de dano no próprio defensor; sem AABB própria |
| Projétil de reflexo | Um projétil por liberação, apontado pela direção normalizada do olhar (fallback `(0,0,1)`) |
| Alvo do projétil | `CombatTools.isValidCombatTarget` no `onHitEntity`; dano `DamageTypes.MYSTIC_SHIELD` com knockback `DEFAULT` |
| Anti-magia | `onAntiMagic` descarta o projétil sem dano |

## 5. Resultado

O refletido é dano acumulado, não um multiplicador fixo da power: `accumulated * (power/100) * MYSTIC_SHIELD * (supporter ? 2 : 1)`.
`UI` mostra `round(multiplier*100)` como porcentagem; o valor exibido depende da power efetiva e do multiplicador configurado.
`spellLevel` participa somente via `getSpellPower(spellLevel, caster)`; nenhum ID numérico de registry foi inferido.

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
- Pontos observáveis: multiplicador `MYSTIC_SHIELD`, bônus `ProtectionSpellSupporter`, limiar frontal `0.25`, janela de dedupe `10` ticks, vida de fade `4` ticks e offset do projétil.
- Nenhum desses pontos é um hook mutador homologado; alterá-los exigiria decisão de engenharia fora deste projeto.
- Sem cura, invocação persistente, área de dano ou debuff próprios (`N/A` com justificativa: fluxo de cancelamento e projétil único).
- `DamageMultiplierServerConfig` declara default `1.0`/faixa `[0.1,10.0]`; config instalada `NÃO VERIFICADA`.

## 7. Possibilidades de perks

| Spell power | `50 + 25*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Mana | `15 + 3*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Cooldown | `15.0` s declarado; efetivo `NÃO VERIFICADO` |
| Cast time | `200` ticks declarado |
| Multiplicador de reflexo | `power/100 * MYSTIC_SHIELD`, `x2` com `ProtectionSpellSupporter` |
| Janela por fonte | `10` ticks; chave de fonte vazia não é deduplicada |
| Fade do escudo | `4` ticks no servidor |

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

1. `SpellRegistry` registra `mystic_shield` e o `DefaultConfig` fixa rareza, nível, cooldown e cast contínuo.
2. `onCast` cria/reusa o escudo e zera o ledger somente quando um novo escudo é aceito.
3. `LivingIncomingDamageEvent` cancela o dano frontal, acumula o valor e descarta projétil direto.
4. `onServerCastComplete` libera o valor acumulado como um projétil de dano, salvo contrafeitiço.
5. `MysticShieldProjectileEntity.onHitEntity` aplica `applySpellDamage` com `DamageTypes.MYSTIC_SHIELD`; `onAntiMagic` descarta sem dano.
6. Entidades, tipos de dano e eventos pertencem à mesma raiz semântica; não são contados como objetos independentes.

## 9. Concepção de nova magia

Defesa contínua que transforma dano frontal absorvido em um único projétil de reflexo no fim do cast. O contrato distingue o multiplicador declarado da configuração efetiva, a janela de dedupe por fonte e a flag de contrafeitiço. Útil como referência de como o provider mantém estado por jogador sem criar um novo feitiço.

## 10. Verificação e pendências

Bytecode SHA-exato confirma `mystic_shield`, `50/25/15/3/200`, cooldown `15.0`, divisor `100.0`, constantes `0.25`/`10`/`4` e as chaves `MYSTIC_SHIELD` de `DamageMultiplierKey` e `DamageTypes`. Fontes de apoio documentam PDC, eventos e lifecycle. Config efetiva, QA físico, hook mutador e universo integral do provider permanecem `NÃO VERIFICADOS`.

## Localizadores para Codex — resumo operacional

Defesa contínua que transforma dano frontal absorvido em um único projétil de reflexo no fim do cast. O contrato distingue o multiplicador declarado da configuração efetiva, a janela de dedupe por fonte e a flag de contrafeitiço. Útil como referência de como o provider mantém estado por jogador sem criar um novo feitiço.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
