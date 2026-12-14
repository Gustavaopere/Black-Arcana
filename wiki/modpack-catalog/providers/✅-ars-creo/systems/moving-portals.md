# Ars Portals on moving contraptions

State: `SOURCE-PINNED 5.4.0 / RUNTIME QA PENDING`

Ars Creo registers movement + collision behavior for the existing Ars Nouveau Portal Block and marks Portal/Ritual blocks movement-allowed through Create's movement check.

Portal destination data is reconstructed from stored NBT (`warp`, dimension id, rotation/display/horizontal fields). Entity transfer delegates to Ars `PortalTile.teleportEntityTo` rather than implementing a second teleport engine.

The behavior ignores the contraption entity itself and processes entities occupying the moving portal cell through tick/new-position and moving-collision paths.

This proves moving Ars portal support, not Black Arcana displacement authorization. Cross-dimensional safety, claims and full-pack portal-addon interaction remain runtime QA.

## Engenharia causal para perks — 17/10/2026

**Proveniência:** mod ID `ars_creo`, JAR instalado documentado `ars_creo-1.21.1-5.4.0.jar`, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`. Código da versão `5.4.0`: `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2` (**SOURCE_CAUSALITY**, sem equivalência binária completa nem QA do pack). Referência histórica de outubro com Ars Nouveau `5.13.1` e Create `6.0.10`. A revisão abaixo usa `5.14.0`. **Ars Creo não registra glyph próprio: +0 IDs novos.**

**Portais móveis — teleporte e status** — efeito do provider externo/integração Create, não nova raiz mágica.

| Eixo | Mecanismo no source pinado | Limite de perk |
|---|---|---|
| Destino/state | PortalData é recriado do NBT de movimento: `warp` BlockPos, `dim` string, `xRot/yRot` float, `display` e `horizontal`; guarda um `HashSet<Entity>` local não usado para dedup explícito no método auditado. | Não transformar informação de destino em target validado de Black Arcana; dimensões/claims provider-owned. |
| Scan e trigger | visitNewPosition consulta entidades em `new AABB(pos)`; tick consulta `new AABB(BlockPos.containing(context.position))`, ambos somente servidor, e colisão também chama `PortalBehavior.handleEntity`. Não há intervalo de cooldown explícito em handleEntity. | Risco potencial de ações repetidas em vários callbacks; validar com contador observado, não inferir recast seguro. |
| Filtro | Ignora exatamente a entidade da própria contraption; as demais passam à tentativa de teleport sem filtro player/mob no corpo da bridge. | Atributos/target type de perk não alteram quem entra no portal sem hook de PortalTile. |
| Teleport | Se server, `warpPos != null`, `dimID != null`, chama `PortalTile.teleportEntityTo(entity, getServerLevel(dim),warpPos,rotationVec)`; o feedback requer retorno não nulo e segunda resolução válida do destino. Não mede sucesso via evento BA. | Sem segundo `teleportEntity` ou Mastery apenas por contato AABB. |
| FallDistance e nulidade | `entity.fallDistance=0` depende de alcançar o epílogo @198. Os retornos @24 e @92 o evitam. O teste de nível ausente @92 ocorre depois da chamada ao host. | ⚠️ QA contato sem destino/resolver dimension inválida, atravessamento sem teleporte, fall damage; fail-closed. |

**Âncoras verificáveis:** [PortalBehavior.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/contraption/PortalBehavior.java#L26-L89) · [PortalMovingInteraction.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/contraption/PortalMovingInteraction.java#L9-L18) · [CreateCompat.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/CreateCompat.java#L38-L48).

**Aceitação pendente:** Cross-dimension (destino válido, missing, dimensão descarregada), jogadores/animais/projéteis, portal parado e atravessamento múltiplo, duplicates tick+collision, claims/proteção, fallDistance antes/depois, retry após cancelamento, reload e portal de outro addon. O RPG Skill Tree não controla o runtime Ars/Create. **0 adapters homologados, +0 IDs de magia.**

## Nível 2 — revisão de 14/12/2026

[Escopo e evidência reproduzível](../EXACT-5.4.0-N2-SCOPE.md) para Ars Creo 5.4.0, Ars Nouveau 5.14.0, Create 6.0.10 e NeoForge 21.1.250. Os números após `@` indicam offsets JVM decimais no método citado.

**Leitura técnica** para Minecraft 1.21.1 e Java 21. O bloco `ars_nouveau:portal` (@499) transporta entidades por delegação ao Ars. **N/A** para nível, chance, dano direto, projétil, gasto e recarga próprios. O filtro por célula e a dimensão de destino são pontos de observação. Não há contrato de atribuição ao condutor. O cache é do ator. A reconstrução após remontagem depende dos dados do bloco. Os offsets dos IDs referem-se a `BlockRegistry.<clinit>` do Ars Nouveau. O efeito em execução no modpack permanece **NÃO VERIFICADO**.

- `CreateCompat.setup` @269 registra `CreateCompat$1.isMovementAllowed`. Em @10–38 esse teste responde `SUCCESS` para portal ou braseiro e `PASS` para outros blocos. `BlockMovementChecksImpl.isMovementAllowed` @34–61 no Create 6.0.10 usa a primeira resposta diferente de `PASS` antes da regra padrão. A inclusão em `create:brittle` afeta outra consulta, `isBrittleFallback` @148–155, sujeita aos checks anteriores e às tags efetivas.
- A permissão de movimento sozinha não garante inclusão. `Contraption.searchMovedStructure` @58–79 pode pular a adição automática da âncora frágil à fila e ainda consultar a fronteira inicial. Em `moveBlock` @822–879, um vizinho frágil pode perder a adesão automática por `canStickTo`. Supercola, conexão direcionada e a direção do avanço com suporte ainda influenciam a fila @940–978. Testar montagem e desmontagem separadamente da viagem.
- `Contraption.addBlock` @174–202 e `lambda$readNBT$7` @27–56 associam interatores por posição. `ContraptionCollider.collideEntities` @878–906 aciona a colisão. `PortalMovingInteraction.handleEntityCollision` @5/8 acessa `getActorAt(localPos).right` antes de testar o contexto @18–21 e delegar @25. `Contraption.getActorAt` @40–52 pode devolver nulo. A guarda cobre contexto nulo em par existente. Verificar a correspondência entre ator e interator após remontagem.
- `com.hollingsworth.ars_creo.contraption.PortalBehavior.getData` guarda em `temporaryData` o destino `warp`, `dim`, `Vec2(xRot,yRot)`, `display`, `horizontal` e conjunto vazio (`19–88`). `visitNewPosition` e `tick` consultam entidades no servidor em uma célula, respectivamente `AABB(pos)` e `AABB(BlockPos.containing(context.position))`. `PortalMovingInteraction.handleEntityCollision` também delega quando encontra o contexto do ator. Sem deduplicação, custo de Source/mana ou cooldown explícitos no handler.
- `handleEntity` descarta `entity.is(context.contraption.entity)` em `18–24`. Para tentar a transferência exige mundo servidor e `warpPos` e `dimID` não nulos (`25–49`). Ausentes filtros locais de jogador, mob, facção e dono. `59` chama `com.hollingsworth.arsnouveau.common.block.tile.PortalTile.getServerLevel`, que usa `ResourceLocation.tryParse`, `ResourceKey.create` e `MinecraftServer.getLevel` em `12/15/24`. Diferenciar dimensão ausente de ID malformado, cujo tratamento seguro não está demonstrado.
- `handleEntity@70` chama `PortalTile.teleportEntityTo(Entity,Level,BlockPos,Vec2)`. O host devolve a entidade original sem movê-la se o destino não é `ServerLevel`, inclusive nulo (`0–17`), ou se o bloco de chegada na mesma dimensão é `PortalBlock` (`65–81`). Coordenadas de chegada `(x+0,5, y, z+0,5)` em `18–48`.
- Na mesma dimensão adiciona ticket `PORTAL` com argumento 3 no chunk do destino (`100`), usa `Vec2.x` como pitch e `Vec2.y` como yaw, com fallback às rotações da entidade quando o vetor é nulo, envia `PacketWarpPosition` (`140–170`), chama `teleportTo` (`189`), escreve rotações (`195/201`) e sincroniza passageiros e controlador elegível (ServerPlayer distinto com conexão, excluindo FakePlayer) (`204–294`). Retorna a própria entidade (`297–298`). Entre dimensões, `299–350` adiciona o mesmo ticket (`317`), monta `DimensionTransition` com `Vec3.ZERO`, yaw `.y`, pitch `.x`, `false` e `DO_NOTHING`, devolvendo o resultado de `changeDimension` (`347`), potencialmente outra instância ou nulo. O teste de `PortalBlock` acima pertence à transferência local.
- **Feedback** em `handleEntity@73`, retorno não nulo leva a nova resolução do destino (`82`). Se faltar o mundo, sai em `92`. Caso contrário, o mundo **de origem** toca `ILLUSIONER_MIRROR_MOVE` em `warp` (NEUTRAL, volume e pitch 1, `107`) e envia quatro partículas `PORTAL` em `(x, y+1, z)` com velocidade `0,1` (`192`) e deslocamentos sorteados pelo mundo de destino. Pode haver feedback sem deslocamento ao atingir um `PortalBlock` na mesma dimensão.
- **Queda** — `196–198` escreve `fallDistance = 0` na entidade **original** quando o fluxo alcança o epílogo. Isso inclui tentativa cujo host devolveu nulo e caminhos sem tentativa por falha dos testes em `25–49`. Os retornos em `24` (própria contraption) e `92` (segunda resolução ausente) pulam essa escrita. O segundo caso inclui o retorno da própria entidade pelo host quando recebe dimensão inexistente. Nenhum desses sinais, isoladamente, confirma uma transferência válida para Mastery.
- Aceitação física pendente. Comparar identidade, dimensão, posição, passageiros e distância de queda antes e depois, inclusive portal como destino local, dimensão ausente, travessia de jogador e mob, veto por proteção e dupla entrada por colisão e tick. Contar deslocamentos aceitos pelo servidor.

## Certificação técnica estática — 29/11/2026

**Estado:** ✅ contrato técnico estático concluído para o recorte desta família; ⚠️ runtime/QA físico pendente.

- **Grau:** `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`.
- **Artefato:** `ars_creo-1.21.1-5.4.0.jar`, mod ID `ars_creo`, v5.4.0, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`; source `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`.
- **Evidência reproduzível:** [EXACT-BINARY-SYSTEMS-5.4.0.md](../EXACT-BINARY-SYSTEMS-5.4.0.md) registra classes, métodos, offsets `javap` e comandos; a cadeia causal permanece ancorada na [matriz](../PERK-CAUSAL-ENGINEERING-MATRIX-5.4.0.md) e na [auditoria](../TECHNICAL-AUDIT.md).
- **Ledger:** entrada `✅-ars-creo/systems/moving-portals.md` em [PERK-READY-CERTIFICATIONS.json](../../../meta/PERK-READY-CERTIFICATIONS.json).
- **Limites:** `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`; config efetiva, execução conjunta de Ars 5.14.0 e Create 6.0.10 e Survival sem teste físico. O certificado individual cobre esta família. A prova de escopo do provider é separada.
- **Limite material específico:** `PortalTile.teleportEntityTo` é a autoridade de destino; o epílogo pode zerar `fallDistance` mesmo sem deslocamento. Isso não autoriza teleporte, retarget ou isenção de queda do Black Arcana.
