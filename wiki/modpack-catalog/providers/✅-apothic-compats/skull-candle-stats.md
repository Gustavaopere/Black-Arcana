# Skull Candle — Arcana e Quanta

**⚠️ Parcial/condicionado — contrato source delimitado, sem certificado.**

## Identidade e proveniência
Apothic Compats, mod ID `apothic_compats`, versão 0.2.4.2, Minecraft 1.21.1 / NeoForge / Java 21. JAR `apothic_compats-0.2.4.2.jar`, SHA-1 físico documentado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CurseForge file 8483936. SHA-256 NÃO VERIFICADO. Source oficial fixado em `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; correspondência de versão demonstrada em gradle.properties; equivalência byte a byte não demonstrada. Ver [proveniência](EVIDENCE-AND-PROVENANCE.md).

Estatística de Amendments; alvo Java `AbstractCandleSkullBlock`, ID de bloco não verificado.

## Ativação, efeitos, parâmetros, targeting e custos
`getArcanaBonus(BlockState, LevelReader, BlockPos): float` retorna 1,25 × `AbstractCandleSkullBlock.CANDLES`. `getQuantaBonus` com mesma assinatura retorna 10 se `CandleSkullBlockTile.getSkull().getBlock()` for wither skeleton skull ou wall skull; senão (inclusive tile ausente/incompatível) 5. Não há casting, RNG, custo, cooldown, dano ou estado adicional. Um único objeto de estatística composta; dois métodos não são dois casts. `@Mixin(remap=false)` implementa `EnchantmentStatBlock`.

## Grafo, estado e interoperabilidade
Fonte: [mixin/SkullCandleBlockMixin.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/mixin/SkullCandleBlockMixin.java) (blob Git retornado: `36d83e5075b15485688b2cc39cbdda3ccd862897`). Entrypoint: [ApothicCompats.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/ApothicCompats.java). A classe/método observado é candidato a leitura/análise, não hook mutador homologado. Autoridade de execução permanece no provider e no consumidor nativo; não replicar procs nem mapear Arcana de encantamento para Arcane Danger. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Validação e pendências
Consumidor exato, limites do estado e condições de carregamento do mixin no stack instalado ainda não demonstrados. Reprodução: `git show 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4:src/main/java/ianm1647/apothic_compats/mixin/SkullCandleBlockMixin.java` no repositório oficial. O source foi consultado pelo GitHub nesta sessão; JAR não baixado nem disassemblado. Não há aprovação de CI ou QA deste lote antes do push.
