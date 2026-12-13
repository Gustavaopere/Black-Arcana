# Magnetic Stability Anchor

**`apprenticecodex:magnetic_stability_anchor`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.magnetic_stability_anchor`). Interpretação funcional em português — impede que o familiar Auto Magnet recolha entidades de item dentro de um volume fixo.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/magnetic_stability_anchor.json` produz 4 por operação. Padrão `RAR/ACA/RAR` com A = `irons_spellbooks:arcane_essence`, C = `minecraft:copper_ingot`, R = `minecraft:redstone`.

`MagneticStabilityAnchorBlock.onPlace` registra a posição no servidor quando o estado anterior era de outro bloco. `MagneticStabilityAnchorBlockEntity.onLoad` também a registra. `ACTIVE_ANCHORS` é um WeakHashMap de ServerLevel para mapas por chunk X/Z com conjuntos de posições imutáveis. A duplicação entre callbacks é idempotente. `onRemove` ao trocar de bloco e `setRemoved` da entidade retiram a posição e limpam conjuntos vazios. Sem dono, timer, pacote de ativação ou NBT de efeito. A proteção dura enquanto registrada naquele mundo.

O bloco aceita `WATERLOGGED`, agenda a atualização de água e usa caixa local de colisão de (4,5, 6, 4,5) até (11,5, 18, 11,5) em dezesseis avos de bloco. O teste de proteção usa a posição da entidade, independentemente dessa caixa. `MagneticStabilityAnchorProtection.preventsItemCollection(ItemEntity)` retorna falso fora de ServerLevel ou sem mapa. Busca chunks com coordenadas candidatas da âncora de `floor(p − 3) + 1` até `floor(p + 2)` por eixo X/Z. Para cada âncora, com centro no canto mínimo do bloco mais 0,5 por eixo, exige simultaneamente `centro − 2,5 ≤ p < centro + 2,5` em X, Y e Z. Basta uma correspondência, inclusive cruzando chunks.

Em [Auto Magnet](../ender/auto-magnet.md), `spell.automagnet.AutoMagnetFamiliarEntity.canCollectItem` descarta removidos e itens fora do alcance do dono antes de consultar a âncora. Se protegido, o item não entra na transferência para os pés do dono nem tem o atraso de coleta removido pelo familiar. Se liberado, ainda há filtros de Solegnolia, drop recente e espaço para jogador. `canCollectOrb` só verifica remoção e alcance. Não inferir bloqueio de XP, coleta manual ou outros ímãs.

Custo contínuo, mana, dano, projétil, recarga e alvo vivo são N/A para este filtro espacial passivo.

## Interoperabilidade

Os callbacks de ciclo de bloco mantêm o índice. Uma perk de alcance teria de alterar conjuntamente os limites dos chunks pesquisados e o volume final. O veto passivo não identifica um artesão ou conjurador apto a receber Mastery. Sobreposição não gera créditos. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [MagneticStabilityAnchorBlock](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/magneticstabilityanchor/MagneticStabilityAnchorBlock.java) · `onPlace(BlockState, Level, BlockPos, BlockState, boolean)` · 36 → `register`.
- [MagneticStabilityAnchorBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/magneticstabilityanchor/MagneticStabilityAnchorBlockEntity.java) · `onLoad()` · 26 → `register`.
- [MagneticStabilityAnchorBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/magneticstabilityanchor/MagneticStabilityAnchorBlockEntity.java) · `setRemoved()` · 22 → `unregister`.
- [MagneticStabilityAnchorProtection](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/magneticstabilityanchor/MagneticStabilityAnchorProtection.java) · `preventsItemCollection(Vec3, Set<BlockPos>)` · 27 → `getX`, 38 → `getY`, 49 → `getZ`.

Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Varrer faces abertas e fechadas, fronteira de chunk, recarga, duas dimensões, âncoras sobrepostas e orbes na mesma posição.
