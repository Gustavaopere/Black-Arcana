# Double Skull — Quanta

**⚠️ Parcial/condicionado — contrato source delimitado, sem certificado.**

## Identidade e proveniência
Apothic Compats, mod ID `apothic_compats`, versão 0.2.4.2, Minecraft 1.21.1 / NeoForge / Java 21. JAR `apothic_compats-0.2.4.2.jar`, SHA-1 físico documentado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CurseForge file 8483936. SHA-256 NÃO VERIFICADO. Source oficial fixado em `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; correspondência de versão demonstrada em gradle.properties; equivalência byte a byte não demonstrada. Ver [proveniência](EVIDENCE-AND-PROVENANCE.md).

Estatística de Amendments; classe-alvo `DoubleSkullBlock`, ID de bloco não verificado.

## Ativação, efeitos, parâmetros, targeting e custos
`getQuantaBonus(BlockState, LevelReader, BlockPos): float` consulta block entity na posição. Com `DoubleSkullBlockTile`, compara os dois blocos com `Blocks.WITHER_SKELETON_SKULL`: ambos → 20; exatamente um → 15; nenhum → 10. Block entity de outro tipo/ausente → 10. Não compara variante wall skull. Não cria dano, efeitos, consumo, cooldown ou persistência adicional. `@Mixin(remap=false)` implementa `EnchantmentStatBlock`.

## Grafo, estado e interoperabilidade
Fonte: [mixin/DoubleSkullBlockMixin.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/mixin/DoubleSkullBlockMixin.java) (blob Git retornado: `dc88701403789470c81054126c7eb1423955cee1`). Entrypoint: [ApothicCompats.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/ApothicCompats.java). A classe/método observado é candidato a leitura/análise, não hook mutador homologado. Autoridade de execução permanece no provider e no consumidor nativo; não replicar procs nem mapear Arcana de encantamento para Arcane Danger. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Validação e pendências
Consumidor exato agora demonstrado; permanecem pendentes limites de estado e confirmação do alvo na versão instalada. Reprodução: `git show 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4:src/main/java/ianm1647/apothic_compats/mixin/DoubleSkullBlockMixin.java` no repositório oficial. O source foi consultado pelo GitHub nesta sessão; JAR não baixado nem disassemblado. Não há aprovação de CI ou QA deste lote antes do push.

## Consumidor pinado e bloqueio residual

[Apothic Enchanting 1.6.2 — evidência compartilhada](EVIDENCE-ENCHANTING-STATS-1.6.2.md): contribuição bruta sujeita a override de registry, posição e transmissor; agregação com clamp [0,100] e consumo nativo de Arcana/Quanta. A classe-alvo e tile foram comprovados no JAR publicado 2.3.5; ainda falta delimitar o getter herdado e o estado incompleto da tile. NO_MUTATION.

## Bytecode exato — 10/12/2026

[Amendments 2.3.5 CF 10047749](https://www.curseforge.com/minecraft/mc-mods/amendments/files/10047749), SHA-1 977395998184616a90789bbdf2e5b5ab8c2e0b51, SHA-256 d90e1ba754bd382c43f1a21f48fb9a4825136b7186373106d8d2129f1cfb046a; [job](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/job/149327803727), [artifact 16429142167](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429142167). Manifest/TOML confirmam versão. DoubleSkullBlock.newBlockEntity(BlockPos,BlockState):BlockEntity instancia DoubleSkullBlockTile (0–9). Tile.getSkullTileUp():BlockEntity offsets 0–4 retorna diretamente innerTileUp, sem guarda; getSkullUp():BlockState offsets 0–16 retorna null quando ausente. saveAdditional e loadAdditional delegam ao EnhancedSkullBlockTile e persistem SkullUp/CandleAbove; a leitura do mixin usa getSkullTileUp().getBlockState() diretamente, portanto o fallback 10 só se aplica a tile externa ausente/incompatível ou comparações válidas, não a um null interno. Possível NullPointerException com innerTileUp ausente e/ou getSkull nulo, não assumir que estado incompleto ocorre em jogo normal. Superclasse EnhancedSkullBlockTile não incluída no extrato anterior; obter getter herdado, inicialização e restauração causal antes da certificação. Fonte 2.3.3 é referência auxiliar, não prova 2.3.5.
