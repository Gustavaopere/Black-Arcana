# Unite Luna

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:unite_luna` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — a raiz não declara interface adicional; a lua é uma entidade da mesma raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `LEGENDARY` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `0.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=160`, `manaCostPerLevel=160`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.uniteluna.UniteLuna` |
| Auxiliares da mesma raiz | `UniteLunaMoonEntity`, `UniteLunaMoonRenderer`, `UniteLunaStaff`, `EntityRegistry.UNITE_LUNA_MOON`, `DamageTypes.UNITE_LUNA`, `DamageMultiplierKey.UNITE_LUNA`, `SoundRegistry.STELLAR_FIRE`, `SoundRegistry.STELLAR_EXPLODE` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("unite_luna", UniteLuna::new)` |
| Config | `LEGENDARY`, nível 1, cooldown `0.0`, `HOLY_RESOURCE`, `CastType.INSTANT`, `setAllowCrafting(false)`, `allowLooting()=false` |
| Construtor | `baseSpellPower=100`, `spellPowerPerLevel=100`, `baseManaCost=160`, `manaCostPerLevel=160`, `castTime=0` |
| Dano | `getDamage = 20.0*power/100 * damageMultiplier(UNITE_LUNA)` |
| Direção | `getLookAngle()`; fallback `Vec3.directionFromRotation(xRot,yRot)` se `lengthSqr()<=1.0E-6` |
| Spawn | base `eye + (0,-0.5,0)`; deslocamentos `0.9, 0.7, 0.48, 0.24, 0.0`; AABB cúbica de meia-extensão `0.75` |
| Fases da lua | `0` desaceleração (`15` ticks), `2` homing (`120` ticks), `3` explosão (`10` ticks; `20` quando `burstKind==2`) |
| Explosão comum | cubo aleatório entre `7.0` e `11.0`, multiplicador de dano `1.0` |
| Anti-magia | cubo `22.0`, multiplicador de dano `3.0` |

Bytecode principal: scratch/holy5_evidence/javap1011_holy5.txt (`javap -classpath <JAR> -p -s -c`, 85 classes, 1.956.829 bytes, EXIT=0, SHA-256 `054398E7450EC63C0B7F8B6CCA6973F0A55658D758A227FEE2B9B7B85963C7EB`). Decompilação de apoio: scratch/holy5_sources.txt (55 fontes Vineflower 1.12.0, 480.288 bytes, EXIT=0, SHA-256 `53C0F1D93895026DB5F938107D7B29E56F3A254902C8272BC932DD6001A985FE`; ferramenta SHA-256 `1DFCFE974395734FA467CE620661C7623D05BA83670DE0529B1FBD63FF548B9D`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` cria a lua somente no servidor e chama `super.onCast`.
2. `spawnMoon` calcula direção normalizada, `setDamage(getDamage(...))`, escolhe posição livre com `pickSpawnPosition`, aplica `shoot(direction)` e `addFreshEntity`.
3. `pickSpawnPosition` testa cinco candidatos; o primeiro sem colisão de bloco vence, e o fallback é a própria base.
4. `UniteLunaMoonEntity.tickServer` alterna entre desacelerar por até `15` ticks, perseguir por até `120` ticks e estourar.
5. `onHitEntity` exige alvo válido; `onHitBlock` estoura em ambos os casos enquanto a fase não for `3`.
6. `explode` inicia burst com cubo `7..11`, aplica dano multiplicado por `1.0` e toca `STELLAR_EXPLODE`; `onAntiMagic` usa cubo `22` e multiplicador `3.0`.
7. `applyBurstDamage` usa AABB centrada, exclui o dono, deduplica por ID e aplica dano com knockback `NO_KNOCKBACK`.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Direção inicial | Olhar normalizado; fallback por rotação se vetor degenerado |
| Posição de spawn | Olhos deslocados `-0.5Y`, até `0.9` blocos à frente |
| Teste de spawn | AABB cúbica de meia-extensão `0.75` contra `getBlockCollisions(null, box)` |
| Perseguição | Velocidade `lerp(clamp(phaseTicks/80,0,1), 0.1, 1.5)` até o limite de `120` ticks, com rebote no chão |
| Área de explosão | Cubo alinhado ao eixo, lado `clamp(size,7,22)`, metade `size*0.5` |
| Tamanho comum | `lerp(random, 7.0, 11.0)`, clamp final `[7,22]` |
| Tamanho anti-magia | `22.0` (teto do clamp) |
| Filtro de alvo | `entity != owner` e `CombatTools.isValidCombatTarget`, dedupe por `getId()` |
| Dano / tipo | `DamageTypes.UNITE_LUNA`, `NO_KNOCKBACK`, `damage * multiplier` |

## 5. Resultado

`20.0*power/100` é o dano base declarado; o multiplicador `UNITE_LUNA` é aplicado pela raiz antes de `setDamage`.
A explosão comum usa dano `1.0x`; anti-magia usa `3.0x` e o cubo máximo `22.0`.
`castTime=0` e cooldown `0.0` são valores declarados; o host pode aplicar regras próprias e permanece `NÃO VERIFICADO`.
`allowCrafting(false)` e `allowLooting()=false` são propriedades declaradas, não configuração efetiva observada.

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
- Pontos observáveis: multiplicador `UNITE_LUNA`, dano base `20*power/100`, distâncias de spawn, meia-extensão `0.75`, tempos `15/120/10/20` e tamanhos `7..11`/`22`.
- A lua, o renderer e o tipo de dano são componentes da mesma raiz; não são contados como novos feitiços.
- Nenhum hook mutador seguro foi demonstrado; `NO_MUTATION`/fail-closed.
- `DamageMultiplierServerConfig` declara default `1.0`/faixa `[0.1,10.0]`; config instalada `NÃO VERIFICADA`.

## 7. Possibilidades de perks

| Spell power | `100 + 100*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Mana | `160 + 160*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Cooldown | `0.0` s declarado; efetivo `NÃO VERIFICADO` |
| Cast time | `0` ticks, coerente com `INSTANT` |
| Dano da lua | `20*power/100 * UNITE_LUNA` |
| Explosão comum | cubo `7..11`, dano `1.0x`, burst `10` ticks |
| Anti-magia | cubo `22`, dano `3.0x`, burst `20` ticks |

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

1. `SpellRegistry` registra `unite_luna` com config lendária, nível único e sem cooldown declarado.
2. `onCast` cria a lua no servidor com dano derivado da power e posição validada por colisão.
3. A entidade percorre fases de desaceleração e homing até colidir ou atingir o limite de ticks.
4. Colisão com entidade válida ou bloco dispara explosão cúbica com dano único por ID.
5. Anti-magia dispara uma explosão maior e mais danosa antes de descartar a entidade.
6. Todos os componentes pertencem à raiz; nenhuma identidade semântica adicional foi inferida.

## 9. Concepção de nova magia

Projétil lendário de curta trajetória que termina em explosão cúbica, com variante mais forte sob anti-magia. A ficha separa dano da lua, multiplicador de explosão, geometria do cubo e janela de homing. Não homologa hook, QA físico ou configuração instalada.

## 10. Verificação e pendências

Bytecode SHA-exato confirma `unite_luna`, `100/100/160/160/0`, `20.0`, `0.75`, `0.9/0.7/0.48/0.24/0.0`, `7.0`/`11.0`/`22.0`, `15`/`120`/`10` e as chaves `UNITE_LUNA` em `DamageMultiplierKey` e `DamageTypes`. Fontes de apoio documentam fases, NBT/entity data e ``applyBurstDamage``. Config efetiva, QA físico, hook mutador e universo integral permanecem `NÃO VERIFICADOS`.

## Localizadores para Codex — resumo operacional

Projétil lendário de curta trajetória que termina em explosão cúbica, com variante mais forte sob anti-magia. A ficha separa dano da lua, multiplicador de explosão, geometria do cubo e janela de homing. Não homologa hook, QA físico ou configuração instalada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
