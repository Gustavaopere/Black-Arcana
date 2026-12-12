# Mysterious Worm — Void Worm Summoning

- Provider: **Alex's Mobs Continued** (`alexsmobs`)
- Version: `2.1.13`
- Exact physical/publisher SHA-1: `50ddafdf3d12b33331e4eecb4ab514ae451baadd`
- Owner item: `alexsmobs:mysterious_worm`
- Semantic type: deliberate supernatural boss-summoning setup/action
- State: `CONDITIONAL`
- Static contract certificate (2026-11-29): ✅ `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR` for the publisher 2.1.13 artifact registered in the sibling modlist.
- Physical artifact divergence: local installed JAR is `2.3.0`; see [divergence dossier](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). No config value is transported between versions.

## Identity and trigger

The exact current artifact implements the summon path from a deliberately obtained/dropped Mysterious Worm item.

Exact `ItemMysteriousWorm.onEntityItemUpdate` checks provider-owned eligibility before settling the summon. The exact gate includes:

- `AMConfig.voidWormSummonable`;
- membership of the current dimension in `AMConfig.voidWormSpawnDimensions`;
- the provider depth condition;
- item liveness.

## Settlement

When the exact provider gates pass, the provider:

- consumes/kills the dropped item entity;
- constructs and configures the Void Worm;
- server-spawns the boss;
- credits the summon advancement to the owner when applicable.

Entity initialization, AI, particles, sounds and downstream boss behavior remain consequences of this same root.

## Exact acquisition chain

Exact current data closes:

- Mysterious Worm production through a Capsid recipe using `alexsmobs:mosquito_larva`;
- Capsid availability through exact provider acquisition/loot surfaces.

Capsid processing is recipe machinery and does not create an additional semantic action identity.

## Deployed config gate

The action identity is exact-current, but effective deployed values for:

- `voidWormSummonable`;
- `voidWormSpawnDimensions`;

are not captured by the current catalog evidence.

Defaults are not substituted for deployed state.

## Disposition

- exact action identity: closed;
- normal provider acquisition chain: structurally closed;
- effective current summon eligibility: unresolved;
- state: `CONDITIONAL`;
- strict contribution from this root: **+0** until deployed gate evidence closes it.

Source: `../EXACT-2.1.13-ARTIFACT-AUDIT.md`.

## Matriz de execução e progressão (2026-10-29)

`Mysterious Worm` é uma **raiz condicional**, não um cast de mão: o JAR exato processa o dropped item em `onEntityItemUpdate` e o server só pode invocar após os gates de config, dimensão, profundidade e item vivo. Capturar configs **implantadas**, não defaults de release futura. Validar `AMC-V01..V03` no servidor físico antes de habilitar perks de spawn ou marcar a raiz como estrita. Mutadores **⛔ fail-closed**; não fabricar um segundo Void Worm. Veja [grafo de aquisição e QA](../EXACT-ARTIFACT-PERK-QA-GATES-2.1.13.md).

## Operandos de controle confirmados no JAR 2.1.13 (2026-10-31)

- `ItemMysteriousWorm.onEntityItemUpdate` exige **`itemY < -60.0d`**, `!isRemoved`, `AMConfig.voidWormSummonable` e dimensão presente em `AMConfig.voidWormSpawnDimensions`. Valores de config implantada seguem desconhecidos.
- O construtor do boss recebe `X,Z` da entidade-item e **`Y=0`** antes de processamento posterior; `setSegmentCount(25 + Random.nextInt(15))` estabelece **25 a 39 segmentos iniciais**. Também executa `setXRot(-90.0f)`, `updatePostSummon=true` e `setBaseMaxHealth(AMConfig.voidWormMaxHealth, true)`.
- **Sequência relevante:** `AMCompat.kill(itemEntity)` aparece antes da verificação `Level.isClientSide`; `Level.addFreshEntity(voidWorm)` ocorre no caminho do servidor. Isso não prova efeito de cliente, nem idempotência sob múltiplos ticks.
- A saída do método é `false`, inclusive no caminho inspecionado de spawn. Significado do retorno no ciclo completo, pós-spawn/IA, gameplay, e hooks mutadores ainda precisam de prova.

**Proveniência:** [mapa de bytecode SHA-exato](../EXACT-CONTROL-OPERANDS-2.1.13.md). Estado semântico `CONDITIONAL` preservado; contrato estático certificado em 2026-11-29, sem promoção de strict, config efetiva ou QA física.

## Certificação consolidada (2026-11-29)

O contrato técnico estático da raiz está certificado no artefato publisher 2.1.13: gatilho por item dropado, `voidWormSummonable`, dimensão em `voidWormSpawnDimensions`, `Y < -60`, liveness do item, consumo da entidade-item, configuração do boss (`25 + Random.nextInt(15)` segmentos, `setXRot(-90.0f)`, `updatePostSummon=true`, `setBaseMaxHealth`), advancement ao owner e spawn no lado servidor. A elegibilidade implantada continua `NÃO VERIFICADA`, portanto a raiz permanece `CONDITIONAL` com contribuição estrita **+0**. Replay, idempotência, AI/pós-spawn, config vigente e QA física são pendências de nível 3. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION`. Ver o [ledger canônico](../../../meta/PERK-READY-CERTIFICATIONS.json).

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

Revalidação diferencial 2.3.0: ItemMysteriousWorm e EntityVoidWorm byte-idênticos; AMCompat.kill projeção idêntica. AMItemRegistry.<clinit> @1870–1881 e lambda$static$88 raridade RARE. CommonConfig.<init>(CodxSettings$Builder)V @848–872 lista default ["minecraft:the_end"]; @898–916 voidWormMaxHealth default 160.0, limites passados 0..1000000; @921–933 voidWormSummonable default true. AMConfig.<clinit> @1116–1117 summonable=true; @1140–1143 maxHealth=160.0. Capsid recipe e loot relevantes inalterados. Não inferir config implantada nem spawn aceito. Pendência: factory VOID_WORM e bake dos campos específicos; certificado histórico preservado.

Esta seção complementa as lacunas anteriores; preserva o estado parcial da 2.3.0. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

## ✅ Revalidação estática 2.3.0 concluída — 02/12/2026

Escopo da raiz de invocação, não combate/IA pós-spawn: STATIC_TECHNICAL_CATALOG_ONLY / SHA_EXACT_BINARY_BEHAVIOR. Publisher 2.3.0 SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898, 27476475 bytes, coincide com fingerprint físico anteriormente registrado, não relido do perfil. Certificado histórico 2.1.13 e selos preservados; modlist publicada ainda 2.1.13.

ItemMysteriousWorm SHA-256 83a8c485b19d8172d1d767103ad36542375e114cfc10b2a5a474de7af3df1307 e EntityVoidWorm SHA-256 7092a8cb80feaffae1dad8c5d327c45ee28632552bfc9b4fdfbd4e2ed349bbd3 byte-idênticos. onEntityItemUpdate(ItemStack,ItemEntity)Z projeção de instruções SHA-256 186b4cb645a59e6623563050e6779d6b6d285b53aecbbd61fb50dae1e445580a igual: gates @0–47, kill @51, factory @54–69, posição @80–88, segmentos 25+nextInt(15) @93–108, rotação @113–115, updatePostSummon @121, maxHealth @126–130, servidor @137–140, advancement @144–191 e spawn @195–200. Helpers kill/create têm projeções idênticas. AMEntityRegistry.<clinit> @1086–1097 registra void_worm via bootstrap #258 para lambda$static$63()EntityType, Code SHA-256 a08bcbdd57a06c8e3157f67fcd3b40d16c498f5e3277c76e2af2d317dcc1c10f; bootstrap #131 REF_newInvokeSpecial liga construtor EntityVoidWorm(EntityType,Level)V. MONSTER, sized(3.4f,3.0f), fireImmune, trackingRange=20, velocityUpdates=true, updateInterval=1; tracking não é alcance de ataque, dimensão não é geometria dos segmentos. AMConfig.bake()V Code SHA-256 82b398b07c59543aed4d531d8aa25107ad03dd6d6c579553b87014de2a6ddefd @4278–4293 lê summonable, @4296–4308 lista de dimensões, @4329–4344 maxHealth; defaults e limites no trecho anterior. voidWormDamageModifier default 1.0, min 0/max 100, bake @4311–4326, dano de IA fora desta raiz. Receita Capsid e recursos pertinentes iguais. Identidade, ativação, parâmetros, targeting, consumo, autoria e seam observável revalidados. CONDITIONAL e +0 estrito preservados: config implantada, aceitação do spawn, replay, hooks e QA não inferidos. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade vigente — seleção da modlist (05/12/2026)

O certificado N2 original do publisher 2.1.13 registrado na main `22ad1820a85924e2f662bc6a9795dbd7ca7d4f67` é a autoridade primária do ledger. A revalidação 2.3.0 acima permanece prova separada, válida para seu artefato; não é substituição automática da versão documentada. Preservam-se os dois conjuntos de evidências. NO_MUTATION; sem reabertura da cadeia previamente certificada.
