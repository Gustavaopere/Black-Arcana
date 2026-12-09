# Magical Dart

**⚠️ Parcial/condicionado — contrato source delimitado, sem certificado.**

## Identidade e proveniência
Apothic Compats, mod ID `apothic_compats`, versão 0.2.4.2, Minecraft 1.21.1 / NeoForge / Java 21. JAR `apothic_compats-0.2.4.2.jar`, SHA-1 físico documentado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CurseForge file 8483936. SHA-256 NÃO VERIFICADO. Source oficial fixado em `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; correspondência de versão demonstrada em gradle.properties; equivalência byte a byte não demonstrada. Ver [proveniência](EVIDENCE-AND-PROVENANCE.md).

Affix `apothic_compats:dart_shooter/magical`; codec `apothic_compats:magical_dart`; variante `apothic_compats:dart_shooter/ancient/magical` condicionada a Ancient Reforging (ausente no snapshot).

## Ativação, efeitos, parâmetros, targeting e custos
`canApplyTo(ItemStack,LootCategory,LootRarity): boolean` exige identidade de categoria DART_SHOOTER e raridade admitida pelo codec. `DartShooterAffixProvider.generate()` declara regular epic/mythic, ancient separado. `AffixEvents.modifyIncomingDamageTags(EntityInvulnerabilityCheckEvent): void` em HIGH delega quando aether carregado. Helper lê entidade direta do DamageSource; exige `AbstractDart` com affix da classe, consultado via `AffixHelper.streamAffixes`. Adiciona `Tags.DamageTypes.IS_MAGIC` e `DamageTypeTags.BYPASSES_ARMOR` ao `DamageSourceExtension`. Não cria dano separado, não cancela evento, não altera magnitude, owner ou alvo; sem custo/cooldown próprios. Categoria reconhece `DartShooterItem` em MAINHAND, prioridade 1000.

## Grafo, estado e interoperabilidade
Fonte: [affix/aether/MagicalDartAffix.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/affix/aether/MagicalDartAffix.java) (blob Git retornado: `08a053ce41dff8b017111f5b56ed503f90c62d26`). Entrypoint: [ApothicCompats.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/ApothicCompats.java). A classe/método observado é candidato a leitura/análise, não hook mutador homologado. Autoridade de execução permanece no provider e no consumidor nativo; não replicar procs nem mapear Arcana de encantamento para Arcane Danger. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Validação e pendências
Verificar JSON distribuído, valores numéricos de DEFAULT_WEIGHT/DEFAULT_QUALITY, cópia de affixes ao projétil e consumo efetivo dos tags no stack 8.8.0. Reprodução: `git show 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4:src/main/java/ianm1647/apothic_compats/affix/aether/MagicalDartAffix.java` no repositório oficial. O source foi consultado pelo GitHub nesta sessão; JAR não baixado nem disassemblado. Não há aprovação de CI ou QA deste lote antes do push.
