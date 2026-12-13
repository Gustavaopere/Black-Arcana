# Spell-Sided Reverse Edge

**Item mágico temporário e identidade de sessão** · `apprenticecodex:spell_side_edge_mirror`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** O espelho ocupa a mão secundária durante Edge Dancer e libera Anchor Blink. A validade do item gerado depende de um identificador, e a sessão também acompanha o item que saiu dessa mão.

## Ativação e consumidores

`ItemRegistry.SPELL_SIDE_EDGE_MIRROR` @2466 → `SpellSideEdgeMirror`. Na ativação pelo servidor de [Edge Dancer](../evocation/edge-dancer.md), `EdgeDancerManager` desativa Bound Sword e Bound Bow, exige dados do jogador e [Spell-Sided Edge](spell-side-edge.md) na principal, gera um UUID e copia a secundária física. `create(UUID, ItemStack)` aplica ao novo item o patch de componentes da principal quando presente (@23–26), escreve o UUID em `CUSTOM_DATA`, chave `apprenticecodex:edge_dancer_instance_id`, e instala o contêiner de [Anchor Blink](../ender/anchor-blink.md) @43–46. A sessão só é gravada após conseguir substituir a mão física.

`AnchorBlink.checkPreCastConditions` exige jogador e `hasRequiredMirror` na mão secundária, depois invoca as condições herdadas. `isGeneratedMirror` combina tipo do item e presença de UUID. A comparação com o UUID da sessão ocorre separadamente em `validateActiveMirrorLocation`. Um espelho no inventário pode satisfazer a validação de localização sem habilitar o cast na mão.

## Parâmetros e custos

O item herda stack de uma unidade, durabilidade 1.561, encantabilidade 22, resistência ao fogo, suporte de varredura e modificadores de mão principal +3 de dano e −1,6 de velocidade. `isValidRepairItem` retorna falso. A ponte da lâmina original ignora dano e velocidade. O perfil de Epic Fight usa `epicfight:dagger`, negação 10, impacto 0,8 e máximo 1. Better Combat condicional herda `bettercombat:dagger`.

Contêiner com um slot para Anchor Blink habilitado, nível 1, bloqueado, na roda, sem exigência de equipar pelo contêiner. O cast declara mana 80, cooldown 30 s, preparação fixa 10 ticks, velocidade 1,8, alcance de estabelecimento da âncora `min(128, 16 × P/100)` blocos e dano solicitado `P/100 × ANCHOR_BLINK` com potência P. O alvo e o teleporte pertencem à magia. A geração do espelho usa a sessão de Edge Dancer, duração `round(1.200 × potência/100)` ticks. Não há cobrança autônoma de mana pela cópia.

`SpellSideEdgeVanillaCombatEvents` condiciona a regra de invulnerabilidade à **ausência** de Epic Fight e Better Combat. Epic Fight #260 consta nesta modlist. Na rota vanilla a lâmina original e o espelho nas mãos habilitam um registro de `AttackEntityEvent` por UUID de jogador, alvo vivo, dimensão e instante. Se `LivingIncomingDamageEvent` não estiver cancelado, no servidor, para ataque direto do jogador, mesma vítima e dimensão e diferença de 0 a 1 tick, consome o registro e zera `invulnerableTime` @123. A guarda usa os tipos, sem exigir o UUID do espelho. O efeito depende da aceitação posterior do dano.

## Autoria e ciclo de vida

`EdgeDancerState` guarda `Active`, `InstanceId`, `StoredOffhandStack` e `HadStoredOffhand`. Há recast, atualização do menu, `EquipmentChangedPacket` e `SyncEdgeDancerStatePacket`. No `PlayerTickEvent.Pre` a sessão exige uma lâmina original no inventário comum ou cursor e o UUID esperado no inventário, mão secundária ou cursor. O teste da lâmina original usa tipo, sem conferir referência à stack inicial. Espelho em slot de armadura invalida a sessão. `deactivate` remove a cópia identificada, limpa os dados e restaura o item guardado na mão livre ou via `placeItemBackInInventory`. Morte, entrada, saída e mudança de dimensão solicitam desativação com remoção do recast.

## Contrato de integração

Separar o ID do item do UUID de sessão e observar ambos no servidor. A duração é controlada por Edge Dancer e o alcance por Anchor Blink. Não conceder Mastery por cópia, retorno de item ou pacote de sincronização. A validade da sessão e os eventos são pontos observáveis. Uma alteração futura exigiria preservar a restauração e evitar duplicação. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SpellSideEdgeMirror](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellsideedge/SpellSideEdgeMirror.java) · `f323deaf84059dcc` · [AbstractSpellSideEdgeItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellsideedge/AbstractSpellSideEdgeItem.java) · `bb456b387d2e296c` · [InitialSpellContainerHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/InitialSpellContainerHelper.java) · `2e85b297dffe9efe` · [EdgeDancerManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/edgedancer/EdgeDancerManager.java) · `86eb74f4f79a5283` · [EdgeDancerState](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/capability/codexspelldata/spellstates/EdgeDancerState.java) · `f36f57de9c1e4178` · [EdgeDancerEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/edgedancer/EdgeDancerEvents.java) · `455b2e9578f93df7` · [AnchorBlink](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/anchorblink/AnchorBlink.java) · `cf0049d7b18b85e8` · [SpellSideEdgeVanillaCombatEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/SpellSideEdgeVanillaCombatEvents.java) · `976082d263875349`

- `data/apprenticecodex/capabilities/weapons/spell_side_edge_mirror.json` · SHA-256 `24d550ed7bcf5a0d6bf8f43c2c7c9ac7342542ab484d421e75e5be16bf0adbe8`
- `data/apprenticecodex/weapon_attributes/spell_side_edge_mirror.json` · SHA-256 `733c1c21814708f8e7072719190ea5f003e290b5b8aeff1195de0b77209e81a0`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.spellsideedge.SpellSideEdgeMirror`

**NÃO VERIFICADO em jogo.** Verificar inventário cheio, cursor, outra lâmina original, espelho sem UUID, recast, morte, relog e mudança de dimensão. Separar o perfil instalado do caminho vanilla e observar os efeitos de Anchor Blink e a devolução do item guardado.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
