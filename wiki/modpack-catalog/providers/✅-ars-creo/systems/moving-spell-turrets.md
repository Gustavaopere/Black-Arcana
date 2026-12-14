# Moving Spell Turrets

State: `SOURCE-PINNED 5.4.0 / RUNTIME QA PENDING`

Ars Creo registers Create behavior on existing Ars Nouveau Basic, Timer and Enchanted Spell Turrets.

- Basic: server-side interaction with the moving actor invokes the shared cast path.
- Timer: positive stored `time` triggers when server game time is divisible by that interval.
- Enchanted: invokes the shared cast path when the moving actor visits a new block position.

The shared cast path decodes Ars spell data, uses Ars resolver/context, charges Source on the contraption first and falls back to nearby Ars Source. Projectile velocity incorporates contraption rotation/motion; Touch uses the provider's moving position/facing logic.

The wrapped caster reports Ars `CasterType.OTHER`; there is no source-supported player Mastery attribution contract here.

Rotating Turret appears in Display Source registration but not in the exact movement-behavior registration list, so moving-cast support for it is not claimed.

Black Arcana must observe this as one provider causal action and never double-settle it.

## Engenharia causal para perks — 17/10/2026

**Proveniência:** mod ID `ars_creo`, JAR instalado documentado `ars_creo-1.21.1-5.4.0.jar`, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`. Código da versão `5.4.0`: `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2` (**SOURCE_CAUSALITY**, sem equivalência binária completa nem QA do pack). Referência histórica de outubro com Ars Nouveau `5.13.1` e Create `6.0.10`. A revisão abaixo usa `5.14.0`. **Ars Creo não registra glyph próprio: +0 IDs novos.**

**Torres mágicas móveis — casting e Source** — efeito do provider externo/integração Create, não nova raiz mágica.

| Eixo | Mecanismo no source pinado | Limite de perk |
|---|---|---|
| Gatilhos e side | Basic: handlePlayerInteraction executa `castSpell` server-side; Timer: `ticksToSignal=context.blockEntityData.getInt("time")`, deve ser positivo e `getGameTime()%ticksToSignal==0`; Enchanted (`EnhancedTurretBehavior`): `visitNewPosition` server-side; Rotating somente registrado como Display Source, não comportamento móvel de cast. | Não criar cron/segundo cast; cooldown real é provider/actor, não timer de RPG. |
| Identidade / caster | Decodifica `spell_caster` NBT via `ANCodecs`; invalidez de `spell.isValid()` aborta. Usa `ANFakePlayer` no `SpellContext` com `ContraptionCaster` e `CasterType.OTHER`; o projétil criado tem owner `FakePlayerFactory.getMinecraft(world)`, distinto do `ANFakePlayer` usado no contexto. | Sem correspondência garantida entre dois FakePlayers e jogador real. Mastery atribuída por proximidade/interação: ⛔. |
| Custo/ordem | Antes de resolver, chama `removeSourceFromContraption(context, spell.getCost(),pos)`; se insuficiente, verifica e debita via `SourceUtil` alcance **6**. Havendo Creative Source Jar, o caminho local retorna true sem debitar. `ContraptionCaster.expendMana` é **no-op**. | O pagamento solicitado usa Source. A consulta também pode alterar o saldo. Não fazer segundo débito/refund ou criar recurso do Black Arcana. |
| Tipo/efeito | Após custo, o método emite projétil apenas se `resolver.castType instanceof MethodProjectile`, ou executa `onCastOnBlock` se `MethodTouch`. **Outros castType não têm branch de efeito nem refund no método examinado**, embora Source já possa ter sido consumido. | ⚠️ QA de perda de Source em tipo não suportado; não inventar fallback para completar conjuração. |
| Geometria/projétil | Direção básica do bloco rotacionada por `context.rotation.apply`; vetor de entrada antes da normalização pelo host = facing×**0.5** + `context.motion`; posição = centro do bloco + facing×**0.7**; `EntityProjectileSpell.shoot(vx,vy,vz,0.4f,0)`. Não há setter per-player de hitbox, dano, AOE ou DamageType. | ⛔ perks de velocidade/target/range ou multiplicação sem seam de Ars/Create e medição de física. |
| Lifecycle | O chamado a `world.addFreshEntity` não é verificado quanto ao retorno; a interação Basic retorna true mesmo se `castSpell` abortou. Source debitado não é prova de spawn aceito. | Progressão só pós-evento causal de cast/hit, com idempotência e owner autenticado. |

**Âncoras verificáveis:** [BasicTurretBehavior.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/contraption/BasicTurretBehavior.java#L14-L38) · [TimerTurretBehavior.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/contraption/TimerTurretBehavior.java#L9-L16) · [EnhancedTurretBehavior.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/contraption/EnhancedTurretBehavior.java#L7-L13) · [ITurretBehavior.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/contraption/ITurretBehavior.java#L26-L80) · [ContraptionCaster.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/contraption/ContraptionCaster.java#L16-L36) · [ContraptionUtils.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/contraption/ContraptionUtils.java#L18-L39).

**Aceitação pendente:** Servidor dedicado com Actor parado/móvel e `time=0/1/N`, Source de um ou vários jars, Source externo a 6 blocos, creative source, MethodProjectile/MethodTouch/outros métodos, dois FakePlayers, permissão/claims, falha de spawn e ownership após reinício. O RPG Skill Tree não controla o runtime Ars/Create. **0 adapters homologados, +0 IDs de magia.**

## Nível 2 — revisão de 14/12/2026

[Escopo e evidência reproduzível](../EXACT-5.4.0-N2-SCOPE.md) para Ars Creo 5.4.0, Ars Nouveau 5.14.0, Create 6.0.10 e NeoForge 21.1.250. Os números após `@` indicam offsets JVM decimais no método citado.

**Leitura técnica** para Minecraft 1.21.1 e Java 21. As torres `ars_nouveau:basic_spell_turret` (@1715), `ars_nouveau:timer_spell_turret` (@1751) e `ars_nouveau:spell_turret` (@638, encantada) executam a composição armazenada. **N/A** para nível, chance, dano, tipo de dano, área de efeito ou recarga universais do Creo. O disparo usa o gatilho do ator e a resolução dos efeitos depende da composição Ars. Separar tempo do ator, custo, velocidade e resolução ao projetar uma perk. Os offsets dos IDs referem-se a `BlockRegistry.<clinit>` do Ars Nouveau. O efeito em execução no modpack permanece **NÃO VERIFICADO**.

- `BasicTurretBehavior.handlePlayerInteraction` devolve `true` no cliente. No servidor exige bloco em `localPos` e par de ator correspondente com contexto. Se faltar um deles devolve `false`. Quando existem, usa `P=BlockPos.containing(ctx.position)` e devolve `true` após a chamada independentemente do resultado. Timer e Enhanced usam seus próprios gatilhos da tabela. `ContraptionCaster.<init>` @29–41 envolve `contraption.getStorage().getAllItems()` em `FilterableItemHandler` para `getInventory`. Considerar o inventário da estrutura ao avaliar efeitos que consomem itens.
- `ITurretBehavior.castSpell` @37–59 posiciona `ANFakePlayer` em P, o BlockPos recebido. Decodifica `spell_caster` @62–87 e checa `Spell.isValid` @94, equivalente a `!isEmpty()` @0–12 do host. `Spell.getCost` @0–96 soma em int, ignora partes nulas e usa `AbstractAugment.getCostForPart(última parte não augment)` @76 quando aplicável ou `getCastingCost()` @87 nos demais casos. Retorna a soma diretamente. Na implementação base, `AbstractSpellPart.getCastingCost` @0–27 usa `COST.get()` quando disponível e `getDefaultManaCost()` em sua ausência. `AbstractAugment.getCostForPart` @12–38 consulta `augmentCosts` da parte anterior se definido. `SpellPartConfigUtil$AugmentCosts.getAugmentCost` @2–28 busca o ID do augment no mapa de configuração, com o custo próprio do augment como padrão.
- `castSpell` @140/144 tenta cobrar o custo local. `ContraptionUtils.removeSourceFromContraption` @23–99 retorna sucesso imediato para jarro criativo e falha sem retirada local se a soma for insuficiente. Em caso suficiente chama `removeWithUpdate` @153/183. Na falha, `castSpell` recalcula o custo **integral** @156/175 para `SourceUtil.hasSourceNearby(P,level,6,custo)` @159 e, se aceita, `takeSourceMultipleWithParticles` @178. Consulta falsa ou retirada nula aborta @184. Ver o risco de alteração na consulta na [ficha de Source](contraption-source-provider.md). A cobrança antecede o teste de forma @190/235, sem devolução explícita para tipo sem ramo, cast recusado ou spawn rejeitado.
- **Touch** — Seja F a direção de `BasicSpellTurret.FACING` no estado. `getDispensePosition` @11–75 produz `D=P+0,5F` a partir das coordenadas inteiras. `castSpell` @241–305 toma `BlockPos.containing(D)`, depois aplica `relative(F)` para WEST/NORTH e `below()` para DOWN. Pelo arredondamento para baixo, resulta **P para EAST, SOUTH e UP, P+2F para WEST, NORTH e DOWN**. @307–369 entrega o canto inteiro desse bloco, face oposta e `inside=false` num `BlockHitResult`, sem rotação adicional pelo contexto. O booleano é descartado @372. A sobrecarga de `SpellResolver.onCastOnBlock(BlockHitResult)` @8–71 exige `canCast`, posta evento cancelável, delega ao método @50 e chama `expendMana` @62 apenas se `SUCCESS`. `EntitySpellResolver.enoughMana` @0–1 retorna true. `MethodTouch.onCastOnBlock(BlockHitResult,…)` chama `onResolveEffect` @7 e carrega `SUCCESS` @89 para retorno @92 após o feedback. Essa sequência não prova alteração efetiva do bloco.
- `SpellResolver.canCast` @8–31 exige que a validação por `ISpellValidator` não apresente erros antes de verificar mana. `SpellResolver.expendMana` @32–44 usa `getExpendedCost`, cujo cálculo considera `getCost` e `ManaUtil.getPlayerDiscounts` @7–31, passa por `SpellCostCalcEvent$Post` @33–50 e usa `max(0,currentCost)` @56–66. A delegação para `ContraptionCaster.expendMana` termina sem nova escrita. Mudar o valor nesse evento não recalcula a retirada anterior de Source.
- **Projectile** — `shootProjectile` @14–61 usa `V=context.rotation.apply(F)`, descarta o retorno de `V.normalize()` @41–44 e passa `U=0,5V+context.motion`. O dono é obtido por `FakePlayerFactory.getMinecraft` @64 e ligado @104. A origem é `P+(0.5, 0.5, 0.5)+0.7V` @107–178, somando meio bloco em cada eixo. `EntityProjectileSpell.shoot(DDDFF)` é chamado @202 com velocidade 0,4f e dispersão 0. O host normaliza U @11, aplica ruído multiplicado pela dispersão @14–65, escala @71 e grava a velocidade @79. Logo o vetor inicial é `0,4f × normalize(U)`, sujeito ao comportamento de `Vec3.normalize` para vetor nulo. O movimento altera a direção. Não há raio de alcance dedutível dessa velocidade isolada. A inserção @208–211 ignora o retorno de `addFreshEntity`. Não atribuir jogador, Mastery ou dano pelo simples disparo.

### Dimensões, tempo e impacto do projétil

O ramo `MethodProjectile` solicita o som configurado @209 de `castSpell` e chama `shootProjectile` uma vez. A ponte constrói uma única `EntityProjectileSpell(Level,SpellResolver)` diretamente. O construtor @1–12 usa `ModEntities.SPELL_PROJ` do **Ars Nouveau**. A versão com tipo explícito @15–59 vincula o resolver e inicializa `pierceLeft` e `numSensitive` com os augments de índice zero. A cadeia de construção inicia `isNoGravity=true`.

| Parâmetro | Contrato de 5.14.0 |
|---|---|
| Tipo de entidade | `ModEntities.<clinit>` @12–59 registra `ars_nouveau:spell_proj` com `noSave`, dimensões **0,5 × 0,5 bloco**, altura dos olhos 0,13, `clientTrackingRange(4)`, `updateInterval(20)` e `fireImmune`. Os parâmetros de rastreamento são de rede. |
| Duração | `MethodProjectile.buildConfig` @12–22 declara `max_lifespan` em segundos, padrão 60, faixa de 0 a 2 147 483 647. `getProjectileLifespan` @23 usa 60 se o campo estiver ausente. `EntityProjectileSpell.getExpirationTime` @3–9 multiplica por 20 em `int`, sujeito a overflow acima de 107 374 182 segundos. |
| Descarte | `tick` @53–58 incrementa `age`. No servidor @86–131 descarta se `age > getExpirationTime()` ou se o resolver for nulo. O limiar padrão é **1 200 ticks** e a comparação é estrita. Outros ramos podem encerrar antes. |
| Busca e impacto | `findHitEntity` @8–28 expande a caixa ao longo do movimento e infla em 1 bloco para a seleção por `ProjectileUtil.getEntityHitResult`. Essa margem serve à busca de candidatos. Em `onHit` @237–246 a igualdade com o dono interrompe o ramo de entidade. Há chamadas condicionais a `SpellResolver.onResolveEffect` @263 para entidade e @433 para bloco. Colisão, resolução e dano aceito são etapas distintas. |

## Certificação técnica estática — 29/11/2026

**Estado:** ✅ contrato técnico estático concluído para o recorte desta família; ⚠️ runtime/QA físico pendente.

- **Grau:** `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`.
- **Artefato:** `ars_creo-1.21.1-5.4.0.jar`, mod ID `ars_creo`, v5.4.0, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`; source `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`.
- **Evidência reproduzível:** [EXACT-BINARY-SYSTEMS-5.4.0.md](../EXACT-BINARY-SYSTEMS-5.4.0.md) registra classes, métodos, offsets `javap` e comandos; a cadeia causal permanece ancorada na [matriz](../PERK-CAUSAL-ENGINEERING-MATRIX-5.4.0.md) e na [auditoria](../TECHNICAL-AUDIT.md).
- **Ledger:** entrada `✅-ars-creo/systems/moving-spell-turrets.md` em [PERK-READY-CERTIFICATIONS.json](../../../meta/PERK-READY-CERTIFICATIONS.json).
- **Limites:** `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`; config efetiva, execução conjunta de Ars 5.14.0 e Create 6.0.10 e Survival sem teste físico. O certificado individual cobre esta família. A prova de escopo do provider é separada.
- **Limite material específico:** Source é debitada antes da seleção de `MethodProjectile`/`MethodTouch`; outros `castType` não têm branch de efeito nem refund no corpo auditado. A identidade do caster é `CasterType.OTHER`/FakePlayer, sem atribuição de Mastery a jogador real.
