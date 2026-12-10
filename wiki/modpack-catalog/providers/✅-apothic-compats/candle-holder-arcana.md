# Candle Holder — Arcana

**⚠️ Parcial/condicionado — contrato source delimitado, sem certificado.**

## Identidade e proveniência
Apothic Compats, mod ID `apothic_compats`, versão 0.2.4.2, Minecraft 1.21.1 / NeoForge / Java 21. JAR `apothic_compats-0.2.4.2.jar`, SHA-1 físico documentado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CurseForge file 8483936. SHA-256 NÃO VERIFICADO. Source oficial fixado em `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; correspondência de versão demonstrada em gradle.properties; equivalência byte a byte não demonstrada. Ver [proveniência](EVIDENCE-AND-PROVENANCE.md).

Subsistema de estatística de encantamento de Supplementaries; alvo Java `CandleHolderBlock`, sem ID de registry demonstrado nesta inspeção.

## Ativação, efeitos, parâmetros, targeting e custos
`getArcanaBonus(BlockState, LevelReader, BlockPos): float` lê `CandleHolderBlock.CANDLES` do estado fornecido. Resultado = 1,25 × número inteiro de velas. Não consulta luz, owner, custo, cooldown, RNG ou alvo de combate. Nenhum efeito adicional é emitido pelo método. `@Mixin(remap=false)` implementa `EnchantmentStatBlock`; consumidor pertence a Apothic Enchanting. O valor é contribuição bruta, não resultado agregado da mesa.

## Grafo, estado e interoperabilidade
Fonte: [mixin/CandleHolderBlockMixin.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/mixin/CandleHolderBlockMixin.java) (blob Git retornado: `dd2ff2ca11dd78d75ceaf9345ad48798cefe2bfc`). Entrypoint: [ApothicCompats.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/ApothicCompats.java). A classe/método observado é candidato a leitura/análise, não hook mutador homologado. Autoridade de execução permanece no provider e no consumidor nativo; não replicar procs nem mapear Arcana de encantamento para Arcane Danger. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Validação e pendências
Consumidor exato agora demonstrado; permanecem pendentes limites de estado e confirmação do alvo na versão instalada. Reprodução: `git show 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4:src/main/java/ianm1647/apothic_compats/mixin/CandleHolderBlockMixin.java` no repositório oficial. O source foi consultado pelo GitHub nesta sessão; JAR não baixado nem disassemblado. Não há aprovação de CI ou QA deste lote antes do push.

## Consumidor pinado e bloqueio residual

[Apothic Enchanting 1.6.2 — evidência compartilhada](EVIDENCE-ENCHANTING-STATS-1.6.2.md): contribuição bruta sujeita a override de registry, posição e transmissor; agregação com clamp [0,100] e consumo nativo de Arcana/Quanta. O source do mixin e a configuração foram verificados; a versão exata do alvo Supplementaries 4.1.4 não foi localizada em source correspondente e o JAR publicado não pôde ser inspecionado. Manter parcial, sem assumir IDs, limites ou invariantes de tiles. NO_MUTATION.
