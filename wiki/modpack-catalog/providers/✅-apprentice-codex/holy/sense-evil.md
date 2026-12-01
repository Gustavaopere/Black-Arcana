# Sense Evil

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:sense_evil` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — a raiz não declara interface adicional; o pacote de destaque é consumido pelo cliente |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `EPIC` |
| Níveis declarados | 3 (`setMaxLevel(3)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `10.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=70`, `manaCostPerLevel=25`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.senseevil.SenseEvil` |
| Auxiliares da mesma raiz | `SenseEvilHighlightManager`, `SenseEvilHighlightVariant`, `SenseEvilHighlightsPacket`, `SenseEvilHighlightRenderEvent`, `UndeadTools`, `SoundRegistry.SENSE_EVIL`, recurso `data/apprenticecodex/sense_evil_highlights/strong.json` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("sense_evil", SenseEvil::new)` |
| Config | `EPIC`, nível 3, cooldown `10.0`, `HOLY_RESOURCE`, `CastType.INSTANT` |
| Construtor | `baseSpellPower=100`, `spellPowerPerLevel=50`, `baseManaCost=70`, `manaCostPerLevel=25`, `castTime=0` |
| Alcance | `getRange = 16.0 + 16.0*power/100` |
| Caixa | centro da AABB do conjurador; meia-extensão `range + ysize*0.5` |
| Entidades | `getEntitiesOfClass(LivingEntity, box, alive && != caster)`; aceita `configuredVariant != null` ou `UndeadTools.isUndead(type)` |
| Escala | `clamp(width*1.2, 0.85, 1.35)`; spawners usam `1.1` |
| Variantes | enum `NORMAL` e `STRONG`; `max()` preserva a maior; `byNetworkId` usa ordinal |
| Recarga | `SenseEvilHighlightManager` lê `sense_evil_highlights/*.json` e grava `entityVariants` por ID de `ENTITY_TYPE` |

Bytecode principal: scratch/holy5_evidence/javap1011_holy5.txt (`javap -classpath <JAR> -p -s -c`, 85 classes, 1.956.829 bytes, EXIT=0, SHA-256 `054398E7450EC63C0B7F8B6CCA6973F0A55658D758A227FEE2B9B7B85963C7EB`). Decompilação de apoio: scratch/holy5_sources.txt (55 fontes Vineflower 1.12.0, 480.288 bytes, EXIT=0, SHA-256 `53C0F1D93895026DB5F938107D7B29E56F3A254902C8272BC932DD6001A985FE`; ferramenta SHA-256 `1DFCFE974395734FA467CE620661C7623D05BA83670DE0529B1FBD63FF548B9D`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` exige servidor, `ServerLevel` e `ServerPlayer`; nada é enviado quando `highlights` está vazio.
2. `collectHighlights` monta a caixa cúbica e executa duas varreduras: entidades vivas e block entities de spawner em chunks carregados (`getChunkNow`).
3. Para cada entidade, `SenseEvilHighlightManager.getConfiguredVariant(type)` substitui a detecção padrão de morto-vivo; a escala é limitada a `[0.85,1.35]`.
4. Para spawners, o NBT de `SpawnData` e de cada entrada de `SpawnPotentials` é convertido em `EntityType`; variantes múltiplas são reduzidas por `max()`.
5. `Networks.sendToPlayer(serverPlayer, new SenseEvilHighlightsPacket(highlights))` entrega a lista ao cliente; `SenseEvilHighlightRenderEvent` é o consumidor visual.
6. O feitiço não produz dano, cura, status ou mudança de mundo; a única consequência observável é o destaque temporário no cliente.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Formato da área | Cubo alinhado ao eixo, centrado na AABB do conjurador |
| Meia-extensão | `range + casterBoundingBox.getYsize()*0.5` |
| Filtro de entidade | viva, diferente do conjurador, e (variante configurada ou `UndeadTools.isUndead`) |
| Escala de entidade | `clamp(width*1.2, 0.85, 1.35)` |
| Chunks de spawner | de `blockToSectionCoord(floor(min/maxX/Z))`, somente `getChunkNow()!=null` |
| Centro do spawner | `Vec3.atCenterOf(blockPos)` e `detectionBox.contains(center)` |
| Dados condicionais | `SpawnData` e `SpawnPotentials` com chaves `entity`/`data`; `EntityType.by(tag)` inválido é ignorado |
| Dano / status | N/A — justificativa: somente coleta e envio de pacote de destaque |

## 5. Resultado

O alcance exibido na UI é `16 + 16*power/100`; a caixa é maior porque soma metade da altura do AABB do conjurador.
A escala do destaque não é a largura bruta: `width*1.2` é limitada inferior e superiormente.
`SenseEvilHighlightVariant.max` usa a ordem do enum, portanto `STRONG` prevalece sobre `NORMAL` quando spawners têm múltiplas entradas.
A presença de `strong.json` no JAR é conteúdo condicional; a configuração de data pack instalada não foi verificada.

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
- Pontos observáveis: fórmula de alcance, meia-extensão da caixa, limites de escala, lista de IDs por data pack e ordem das variantes.
- O `SenseEvilHighlightsPacket` é consumidor de apresentação; não é um hook mutador nem autoridade sobre o dano.
- Sem dano, cura, invocação persistente ou debuff (`N/A` com justificativa: fluxo de varredura e pacote).
- Nenhum ID numérico de registry foi inferido; `byNetworkId` usa ordinal do enum apenas no lado do cliente.

## 7. Possibilidades de perks

| Spell power | `100 + 50*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Mana | `70 + 25*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Cooldown | `10.0` s declarado; efetivo `NÃO VERIFICADO` |
| Cast time | `0` ticks, coerente com `INSTANT` |
| Alcance | `16 + 16*power/100` |
| Escala da marca | `clamp(width*1.2, 0.85, 1.35)`; spawner `1.1` |
| Variantes | `NORMAL`, `STRONG`; `max()` por ordinal |

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

1. `SpellRegistry` registra `sense_evil`; o `DefaultConfig` fixa epic, nível 3 e cast instantâneo.
2. `SenseEvilHighlightManager` carrega listas de IDs por variante via reload listener de recursos.
3. `onCast` coleta entidades e spawners dentro da caixa e converte cada alvo em `TargetData`.
4. `Networks.sendToPlayer` entrega a lista somente quando não vazia.
5. `SenseEvilHighlightRenderEvent` consome o pacote no cliente; nenhum efeito de jogo é aplicado no servidor.
6. Marcações, variantes e pacote pertencem à mesma raiz semântica, sem contagem dupla.

## 9. Concepção de nova magia

Detecção instantânea de mortos-vivos e spawners com destaque visual por cliente. A ficha fixa geometria, filtros, escala e variantes, e deixa explícito que o data pack é conteúdo condicional. Nenhuma manipulação de alvos ou hooks de dano é homologada.

## 10. Verificação e pendências

Bytecode SHA-exato confirma `sense_evil`, `100/50/70/25/0`, `16.0`, `1.2`, `0.85`, `1.35`, `1.1`, `0.5` e as chaves `SpawnData`/`SpawnPotentials`/`entity`/`data`. O JAR contém `data/apprenticecodex/sense_evil_highlights/strong.json`; a lista instalada não foi verificada. Fontes de apoio documentam enum, reload listener e pacote. Config efetiva, QA físico, hook mutador e universo integral permanecem `NÃO VERIFICADOS`.

## Localizadores para Codex — resumo operacional

Detecção instantânea de mortos-vivos e spawners com destaque visual por cliente. A ficha fixa geometria, filtros, escala e variantes, e deixa explícito que o data pack é conteúdo condicional. Nenhuma manipulação de alvos ou hooks de dano é homologada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
