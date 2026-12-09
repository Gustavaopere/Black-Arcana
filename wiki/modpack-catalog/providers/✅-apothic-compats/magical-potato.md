# Magical Potato

**⚠️ Parcial/condicionado — contrato source delimitado, sem certificado.**

## Identidade e proveniência
Apothic Compats, mod ID `apothic_compats`, versão 0.2.4.2, Minecraft 1.21.1 / NeoForge / Java 21. JAR `apothic_compats-0.2.4.2.jar`, SHA-1 físico documentado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CurseForge file 8483936. SHA-256 NÃO VERIFICADO. Source oficial fixado em `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; correspondência de versão demonstrada em gradle.properties; equivalência byte a byte não demonstrada. Ver [proveniência](EVIDENCE-AND-PROVENANCE.md).

Affix `apothic_compats:potato_cannon/magical`; codec `apothic_compats:magical_potato`.

## Ativação, efeitos, parâmetros, targeting e custos
`canApplyTo(ItemStack,LootCategory,LootRarity): boolean` exige POTATO_CANNON e raridade admitida. `PotatoCannonAffixProvider.generate()` declara regular epic/mythic. `AffixEvents.modifyIncomingDamageTags(EntityInvulnerabilityCheckEvent): void` em HIGH delega quando create carregado. Helper exige entidade direta `PotatoProjectileEntity` cujo `AffixHelper.streamAffixes` inclua a classe. Adiciona tags IS_MAGIC e BYPASSES_ARMOR ao DamageSourceExtension. Não emite nova chamada de dano, não muda valor, owner ou alvo; não cancela evento; sem mana/cooldown próprios. Categoria reconhece `PotatoCannonItem` em MAINHAND, prioridade 1000.

## Grafo, estado e interoperabilidade
Fonte: [affix/create/MagicalPotatoAffix.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/affix/create/MagicalPotatoAffix.java) (blob Git retornado: `21eb2b1c27ac230148604035d681f08b73f8edb9`). Entrypoint: [ApothicCompats.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/ApothicCompats.java). A classe/método observado é candidato a leitura/análise, não hook mutador homologado. Autoridade de execução permanece no provider e no consumidor nativo; não replicar procs nem mapear Arcana de encantamento para Arcane Danger. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Validação e pendências
Verificar JSON distribuído, variante ancient e pesos exatos, cópia de affixes ao projétil e consumidores de tags no stack 8.8.0. Reprodução: `git show 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4:src/main/java/ianm1647/apothic_compats/affix/create/MagicalPotatoAffix.java` no repositório oficial. O source foi consultado pelo GitHub nesta sessão; JAR não baixado nem disassemblado. Não há aprovação de CI ou QA deste lote antes do push.
