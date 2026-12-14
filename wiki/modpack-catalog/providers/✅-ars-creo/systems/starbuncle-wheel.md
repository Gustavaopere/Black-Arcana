# Starbuncle Wheel

State: `SOURCE-PINNED 5.4.0 / RUNTIME QA PENDING`

Registry id: `ars_creo:starbuncle_wheel`

## Exact behavior

`StarbuncleWheelTile` is a Create `GeneratingKineticBlockEntity`.

Default source config:

- base generated speed: `16`;
- bonus generated speed: `24`;
- stress capacity registered through Create: `16`.

On load and relevant neighbor-shape updates, the tile recalculates speed. For horizontal facings, if the block on the clockwise side relative to the wheel's facing is in NeoForge tag `storage_blocks/gold`, the wheel uses the bonus speed; otherwise it uses base speed. Vertical facing does not take the gold-block bonus path.

The exact runtime path does **not** search for, bind, feed or tick a living Starbuncle entity. The Starbuncle connection in the exact provider-owned acquisition path is the `ars_nouveau:starbuncle_charm` ingredient used with a Create Water Wheel.

## Authority

- Create owns kinetic network, stress and rotation propagation.
- Ars Creo owns the wheel bridge/block and its configured generator values.
- Ars Nouveau owns the Starbuncle Charm item used by the recipe.
- Black Arcana does not reinterpret kinetic production as mana/Source/Arcane Danger generation.

## QA pending

Validate effective common config, Create stress behavior, update timing and compatibility with moving/sublevel contexts in the installed full pack.

## Engenharia causal para perks — 17/10/2026

**Proveniência:** mod ID `ars_creo`, JAR instalado documentado `ars_creo-1.21.1-5.4.0.jar`, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`. Código da versão `5.4.0`: `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2` (**SOURCE_CAUSALITY**, sem equivalência binária completa nem QA do pack). Referência histórica de outubro com Ars Nouveau `5.13.1` e Create `6.0.10`. A revisão abaixo usa `5.14.0`. **Ars Creo não registra glyph próprio: +0 IDs novos.**

**Starbuncle Wheel — geração cinética** — efeito do provider externo/integração Create, não nova raiz mágica.

| Eixo | Mecanismo no source pinado | Limite de perk |
|---|---|---|
| Registry/config | Uma wheel (`ars_creo:starbuncle_wheel`). Config `COMMON` `wheelBaseSpeed=16`, `wheelMaxSpeed=24`, `wheelStressCapacity=16` defaults; ranges configuráveis, não métricas efetivas de pack. | ⚠️ config loaded QA; valores não equivalem a mana/Source. |
| Sensor posicional | Se FACING é UP/DOWN ou level null, usa base; senão confere bloco em `pos.relative(facing.getClockWise())` com `Tags.Blocks.STORAGE_BLOCKS_GOLD` para ativar speed bônus. `getGeneratedSpeed()` usa `convertToDirection`. | Um bloco de ouro influencia velocidade; não há summon/contagem de Starbuncles. |
| Lifecycle | No `onLoad`, chama `findGoldBlock` e `updateGeneratedRotation`; comportamento de update por vizinho pertence também à classe do bloco. O setter de Stress é registrado em Create `BlockStressValues.CAPACITIES`. | Não tratar neighborUpdate como novo cast, Source generation ou Mastery passiva. |
| Item/acquisition | Starbuncle Charm aparece na receita da wheel (ver ACQUISITION-RECIPES.md), não como entidade vinculada na tick loop examinada. | Não inventar hunger/bind/pet progression. |
| Risco/perf | Sem target, projectile, DamageSource nem mundo alterado por feitiço próprio. Block wheel pode ser motor Create e afetar rede cinética. | ⛔ não injetar overdrive por perks sem Create kinetic/stress contract real. |

**Âncoras verificáveis:** [StarbuncleWheelTile.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/common/block/StarbuncleWheelTile.java#L18-L44) · [CreoConfig.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/CreoConfig.java#L7-L19) · [CreateCompat.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/CreateCompat.java#L31-L49).

**Aceitação pendente:** Config efetiva/speed base+ouro, tag gold custom, direções horizontal/vertical, start/stop chunks, rede stress com dois motores, sobrevivência e desmontagem Create. O RPG Skill Tree não controla o runtime Ars/Create. **0 adapters homologados, +0 IDs de magia.**

## Nível 2 — revisão de 14/12/2026

[Escopo e evidência reproduzível](../EXACT-5.4.0-N2-SCOPE.md) para Ars Creo 5.4.0, Ars Nouveau 5.14.0, Create 6.0.10 e NeoForge 21.1.250. Os números após `@` indicam offsets JVM decimais no método citado.

**Leitura técnica** para Minecraft 1.21.1 e Java 21. A máquina `ars_creo:starbuncle_wheel` gera rotação. **N/A** para níveis, custo mágico, alvo vivo, dano, projétil, duração e recarga. A condição é espacial e contínua. A orientação persiste no estado do bloco e a velocidade é recalculada ao carregar. A configuração altera todas as rodas que a consultam, sem escopo de proprietário ou atributo individual. O efeito em execução no modpack permanece **NÃO VERIFICADO**.

- `ModBlockRegistry` define som de pedra, resistência à quebra 2, resistência a explosões 6, luz 10 e ausência de oclusão. A [receita](../ACQUISITION-RECIPES.md) usa `ars_nouveau:starbuncle_charm` e `create:water_wheel`. `StarbuncleWheelBlock` usa renderização animada e raios de partícula de 1 (inicial) e 1,125 (alvo). `hideStressImpact()` retorna verdadeiro. Esses parâmetros de apresentação não medem o alcance de um efeito nem a capacidade cinética.
- `ArsCreo.<init>` @18/24 registra o tipo `COMMON`. O nome do campo `SERVER_CONFIG` não determina o lado. Em `CreoConfig.<clinit>` os dois valores de velocidade admitem inteiros de 0 a 2 147 483 647 e a capacidade admite de 0 a `Double.MAX_VALUE`. O resultado depende da configuração carregada. `wheelMaxSpeed` **substitui** a base sob a condição de ouro. Pode inclusive ser menor que a base.
- `StarbuncleWheelBlock.getStateForPlacement` consulta a posição de apoio na direção oposta à face clicada. Herda `FACING` de outra roda nesse apoio. Caso contrário usa a direção horizontal do jogador @6, com teste de agachamento @93 e inversão @119. O estado inicial aponta ao norte. `hasShaftTowards` aceita os dois extremos do eixo. `findGoldBlock` @45/54 consulta o vizinho no sentido horário da face horizontal e a tag de blocos de armazenamento de ouro. O resultado escolhe @63 ou @75. A roda não consome o bloco.
- `onLoad` @5/9 recalcula o valor e a rotação. `updateShape` ignora `WrappedLevel` @2. Nos demais casos solicita `updateWheelSpeed` @15, que refaz a busca, atualiza a rotação e marca a alteração. `getGeneratedSpeed` @17 delega a `KineticBlockEntity.convertToDirection` @1–16, positivo para eixos orientados a leste, sul ou cima e negativo para oeste, norte ou baixo.
- `CreateCompat.setup` registra o fornecedor em `BlockStressValues.CAPACITIES`. No Create 6.0.10, `KineticBlockEntity.calculateAddedStressCapacity` @4/7/11 consulta a capacidade, converte para `float` e guarda `lastCapacityProvided`. Para fonte aceita na rede, `KineticNetwork.getActualCapacityOf` @13/17/20/23 multiplica o coeficiente armazenado por `abs(generatedSpeed)` via `getStressMultiplierForSpeed`. Nos padrões, a contribuição bruta é **256 SU** (16 × 16) ou **384 SU** (16 × 24). A capacidade líquida disponível depende da rede e das cargas. Verificar inversão, remoção do ouro, reentrada na rede e configuração com velocidade zero antes de inferir produção.

## Certificação técnica estática — 29/11/2026

**Estado:** ✅ contrato técnico estático concluído para o recorte desta família; ⚠️ config/QA físico pendente.

- **Grau:** `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`.
- **Artefato:** `ars_creo-1.21.1-5.4.0.jar`, mod ID `ars_creo`, v5.4.0, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`; source `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`.
- **Evidência reproduzível:** [EXACT-BINARY-SYSTEMS-5.4.0.md](../EXACT-BINARY-SYSTEMS-5.4.0.md) registra classes, métodos, offsets `javap` e comandos; a cadeia causal permanece ancorada na [matriz](../PERK-CAUSAL-ENGINEERING-MATRIX-5.4.0.md) e na [auditoria](../TECHNICAL-AUDIT.md).
- **Ledger:** entrada `✅-ars-creo/systems/starbuncle-wheel.md` em [PERK-READY-CERTIFICATIONS.json](../../../meta/PERK-READY-CERTIFICATIONS.json).
- **Limites:** `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`; config efetiva, execução conjunta de Ars 5.14.0 e Create 6.0.10 e Survival sem teste físico. O certificado individual cobre esta família. A prova de escopo do provider é separada.
- **Limite material específico:** `16`/`24`/`16` são defaults declarados; valores efetivos dependem da config do pack e Create é authority de stress/rede. Não há Starbuncle vivo vinculado nem geração de Source/Mana neste contrato.
