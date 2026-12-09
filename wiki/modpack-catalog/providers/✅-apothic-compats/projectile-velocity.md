# Projectile velocity — passe de atributo

**⚠️ Parcial/condicionado — contrato source delimitado, sem certificado.**

## Identidade e proveniência
Apothic Compats, mod ID `apothic_compats`, versão 0.2.4.2, Minecraft 1.21.1 / NeoForge / Java 21. JAR `apothic_compats-0.2.4.2.jar`, SHA-1 físico documentado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CurseForge file 8483936. SHA-256 NÃO VERIFICADO. Source oficial fixado em `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; correspondência de versão demonstrada em gradle.properties; equivalência byte a byte não demonstrada. Ver [proveniência](EVIDENCE-AND-PROVENANCE.md).

Mecânica transversal sem resource ID próprio; `AttributeEvents.proj(EntityJoinLevelEvent): void`, registrada pelo entrypoint.

## Ativação, efeitos, parâmetros, targeting e custos
Qualquer `Projectile` no evento: retorna no cliente ou com boolean persistente `apothic_compats.proj.done=true`. No servidor, com owner `LivingEntity`, multiplica os três componentes da velocidade atual pelo valor corrente de `ALObjects.Attributes.ARROW_VELOCITY`: v' = v × a. Mesmo sem owner vivo, grava marker true; portanto não há nova oportunidade neste handler caso owner seja definido depois. Não altera posição, dano, alvo, cooldown, custo ou charges; não impõe clamp adicional. A autoridade do atributo pertence a Apothic Attributes. Sem segunda multiplicação pelo Black Arcana.

## Grafo, estado e interoperabilidade
Fonte: [event/AttributeEvents.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/event/AttributeEvents.java) (blob Git retornado: `ad1970803d9e142f093478995460864a7718c760`). Entrypoint: [ApothicCompats.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/ApothicCompats.java). A classe/método observado é candidato a leitura/análise, não hook mutador homologado. Autoridade de execução permanece no provider e no consumidor nativo; não replicar procs nem mapear Arcana de encantamento para Arcane Danger. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Validação e pendências
Verificar efeito de outros listeners, ordem de inicialização, persistência efetiva após reload e possível interação com escalonamento nativo; não homologar mutação. Reprodução: `git show 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4:src/main/java/ianm1647/apothic_compats/event/AttributeEvents.java` no repositório oficial. O source foi consultado pelo GitHub nesta sessão; JAR não baixado nem disassemblado. Não há aprovação de CI ou QA deste lote antes do push.
