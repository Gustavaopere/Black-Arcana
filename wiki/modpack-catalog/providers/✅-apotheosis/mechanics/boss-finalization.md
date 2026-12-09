# Boss Finalization

**✅ Contrato técnico estático — extensão de finalização de bosses vanilla.**

## Identidade

Apotheosis 8.9.0, Minecraft 1.21.1, NeoForge, Java 21; release oficial `7dd7cec26830074f1745529eb8f1f533092733d0`; JAR previamente documentado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada continua 8.8.0. Escopo da fonte pinada, sem presumir instalação ou paridade binária nova. Não é entidade ou spell novo: dois callsites da mesma extensão EVENT de finalização.

## Ativação, parâmetros e comportamento

`EndDragonFightMixin.apoth_finalizeEnderDragons` injeta em `createNewDragon` antes de `ServerLevel.addFreshEntity(Entity):boolean`. Captura o dragão local, dificuldade na posição dele; invoca `EventHooks.finalizeMobSpawn(dragon,level,difficulty,EVENT,null)`. `WitherSkullBlockMixin.apoth_finalizeWithers` injeta em `checkSpawn(Level,BlockPos,SkullBlockEntity):void` antes de `Level.addFreshEntity(Entity):boolean`; dificuldade na posição do crânio recebido, entidade Wither local, mesmo tipo EVENT, dados null. Não altera padrões de construção, cristais, cooldown ou requisitos de spawn do host. Wither: host server, crânio apropriado, dificuldade não peaceful, padrão válido e criação não nula; estrutura já quebrada e critérios de invocação já chamados antes do add. Dragão: caminho do controlador de luta, após criação não nula, fase inicial e posicionamento. Não se aplica automaticamente a toda criação de entidade via comandos, ovos ou outro mod.

NeoForge posta FinalizeSpawnEvent; se não cancelado chama mob.finalizeSpawn com valores do evento; cancelamento da finalização não equivale a cancelamento do spawn. Apotheosis ApothMobEvents.finalizeMobSpawns LOW ignora cancelado/spawnCancelado ou ausência de jogador mais próximo (-1, false), usa contexto de tier na posição do mob. EVENT não satisfaz gate NATURAL/CHUNK_GENERATION de invader; permanece caminho de TierAugments, Augmentation e seleção de Elite quando seus predicados permitirem. Não garante Elite, afixo ou bônus específico; ver fichas de [tier augments](../tier-augments/INDEX.md), [augmentation](../augmentations/INDEX.md), [elites](../elites/INDEX.md). EntityJoinLevel fallback de tier augment e attachment TIER_AUGMENTS_APPLIED não constituem segundo cast. Nenhum custo próprio, alvo adicional, dano direto, mana ou duração. Custo/estrutura original pertencem ao host.

## Boundary

Eventos de finalização e adição do host, distinção entre entidade criada e adicionada. Não chamar finalizeSpawn duas vezes; não assumir reembolso de estrutura se cancelado. Não inferir resultado de outros listeners ou versão host divergente.

## Authority e limites

Contrato estático do comportamento nativo; não criar chamada paralela nem duplicar efeito. `NO_MUTATION`, fail-closed, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova inspeção binária ou QA física. Reprodução e fontes em [dossiê](../EVIDENCE-8.9.0-MOB-LIFECYCLE-GEM-SMASHING.md).

## Versão declarada 8.8.0 — contrato estático ativo

EndDragonFightMixin, WitherSkullBlockMixin, ApothMobEvents e MHFMixinLivingEntity invariantes na árvore; mixins 8.8.0 b8b992e6 explicitamente incluem os dois callsites; Apotheosis.java a91bf132 mantém listeners, delta só registra AttributeTogglesPayload 8.9.0. Mesmo host NeoForge 21.1.250. EVENT não entra no ramo NATURAL; consumidores de tier/elites 8.8.0.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
