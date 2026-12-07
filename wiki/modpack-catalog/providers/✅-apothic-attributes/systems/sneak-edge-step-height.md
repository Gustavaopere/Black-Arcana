# sneak-edge-step-height — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Alteração do limite de descida ao agachar em Player.maybeBackOffFromEdge. [Proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

PlayerMixin @WrapOperation invocação maxUpStep()F em maybeBackOffFromEdge; condições de agachar e movimentação são do host.

## 3. Efeitos primários e secundários

Limita altura de descida considerada nessa chamada, evitando avanço para desnível maior que limite; não redefine maxUpStep global nem movimento fora desse método.

## 4. Parâmetros e fórmulas

retorno min(original.call(player),0,6F) em blocos; sem piso adicional.

## 5. Grafo técnico, targeting e consumidores

Player.maybeBackOffFromEdge → apoth_dontFallOffACliff(Player,Operation<Float>) → maxUpStep original; alvo jogador próprio.

## 6. Autoria, estado e persistência

Nenhum attachment ou estado independente; movimento e colisão do host.

## 7. Interoperabilidade e custos

Sem cast, mana, cooldown ou reserva; não aplicar limite global em outros callsites. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Não implementar mixin, duplicar efeito, alterar settlement ou presumir configuração física. A integração futura exige homologação separada.

## 8. Validação e pendências

Inspeção de fonte fixada em 686361b2c7b0e76bf4158890bb8a2e42ef805622: [PlayerMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/PlayerMixin.java). Reproduzir com `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/mixin/PlayerMixin.java` no repositório oficial. Sem confirmação de JAR local, config/datapack efetivo, execução física ou hook externo. Contrato limitado à árvore de fonte e às condições descritas.
