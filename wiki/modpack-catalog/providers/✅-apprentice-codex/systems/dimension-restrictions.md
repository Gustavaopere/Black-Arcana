# Dimension Restrictions · admissão de magias por dimensão

**Sistema compartilhado · chave documental** · `apprenticecodex:dimension_restrictions`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** O servidor avalia o identificador de dimensão recebido pela regra de cada magia.

## Ativação e consumidores

`SpellsServerConfig` encaminha as consultas de `DemicreatorWingsServerConfig`, `RemoteEyeServerConfig` e `RiftHoleServerConfig` a `SpellDimensionRestrictionServerConfig.isDimensionAllowed(ResourceLocation)`. Cada seção mantém suas próprias listas. O sistema não autoriza viagem de forma geral. O chamador determina qual dimensão consultar e em qual fase.

## Parâmetros e custos

`dimensionDenylist` e `dimensionAllowlist` começam vazias. `enableDimensionAllowlist` começa falso. Cada entrada precisa conter dois-pontos e ser aceita por `ResourceLocation.tryParse`. A negativa @5 tem precedência. Sem coincidência, aceita se a lista positiva estiver desligada, ou exige coincidência positiva @27. Assim, ativar a lista positiva vazia recusa todas e um ID nas duas listas é recusado.

## Autoria e ciclo de vida

Entrada lógica por dimensão. Não seleciona entidades, não define geometria nem resolve dano ou custos. A presença de setters para GameTest não demonstra uma permissão de runtime. A configuração efetiva e as permissões de área do modpack requerem verificação.

## Contrato de integração

Preservar a negativa do servidor. Uma aprovação deste predicado não substitui claims, restrições de destino, consumo nem sucesso. Deduplicar Mastery pelo resultado da magia. Não alterar listas por jogador. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SpellDimensionRestrictionServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/spell/SpellDimensionRestrictionServerConfig.java) · `13bbf183153a27be` · [SpellsServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/SpellsServerConfig.java) · `4b9dceae030f6a2a` · [DemicreatorWingsServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/spell/DemicreatorWingsServerConfig.java) · `6cd9709c353c837a` · [RemoteEyeServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/spell/RemoteEyeServerConfig.java) · `d93e91d962366737` · [RiftHoleServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/spell/RiftHoleServerConfig.java) · `051ad4ca5a412bb9`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.config.spell.SpellDimensionRestrictionServerConfig`

**NÃO VERIFICADO em jogo.** Comparar listas vazias, sobreposição, duas dimensões e as três magias. Observar destino, início recusado e encerramento com mudança de dimensão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
