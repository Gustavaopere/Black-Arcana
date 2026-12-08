# Festive

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** Certificado estático de fonte pinada, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, sem nova equivalência binária. Usar o contrato 8.8.0 em Identidade e evidência, Comportamento e targeting, Parâmetros por raridade e Integração e validação. A disassembly 8.9.0 é evidência histórica, não offsets certificados do JAR 8.8.0. [Reconciliação e consumidores](../../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

**Histórico — contrato técnico estático da 8.9.0, JAR físico anteriormente auditado.**

## Histórico diferencial da versão 8.9.0 (05/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/festive, codec apotheosis:festive. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/festive.json; SHA-256 atual 1b58741c8bd4f7227b1aa2a08e6c8ba9364f4b5c1e03a7fdf844c759f2047a6b, histórico 1b58741c8bd4f7227b1aa2a08e6c8ba9364f4b5c1e03a7fdf844c759f2047a6b; JSON semanticamente igual. Definição stock: {"categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "basic_effect", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "type": "apotheosis:festive", "values": {"apotheosis:epic": {"chance": {"max": 0.05, "min": 0.02, "step": 0.005}, "rolls": 20}, "apotheosis:mythic": {"chance": {"max": 0.06, "min": 0.03, "step": 0.005}, "rolls": 20}}}.

Epic/Mythic basic_effect, LivingDropsEvent LOW, source.getEntity Player e mão principal atual. modifyEntityLoot (0–486): rejeita vítima Player, apoth.no_pinata, fonte sem Player, coleção vazia ou instância inválida. RNG player.level.random.nextFloat <chance, Epic .02–.05, Mythic .03–.06 passo .005, L=2 .08/.09. Som/partículas, snapshot dos drops; para cada original não marcado e sem tag apotheosis:cannot_be_duplicated cria 20 ItemEntity adicionais com ItemStack.copy (count preservado, não nova loot roll). Novas entidades usam level do player, posição inicial do original; toda coleção reposicionada na vítima, velocidades x/z=-.3+.6U, y=.3+.3U, U=nextDouble da vítima. Sem explosão danosa, sem duplicar XP; 21 stacks por original elegível condicionadas ao proc, não 21 itens unitários nem 21x de todo loot. Sem CD/mana/projétil; eventos e inserção do host determinam resultado.

Produtores, consumidores, condições, fórmulas, autoria, estado, targeting e limites no [dossiê físico](../../EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md) e [delta compartilhado](../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast ou mana próprios; cooldown e efeitos conforme acima, custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Contrato ativo — versão declarada 8.8.0

As seções seguintes registram a evidência de fonte pinada da versão declarada. Em divergência prevalece o contrato 8.8.0.


## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/festive; tipo apotheosis:festive; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [festive.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/festive.json); blob Git SHA-1 `1b36340a24ee5254f91d4988c3f775516b311d80`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

[AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) drops(LivingDropsEvent) LOW exige source.getEntity Player, consulta main hand atual, streamAffixes. [FestiveAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/FestiveAffix.java) rejeita vítima Player ou apoth.no_pinata, lista vazia e instância inválida, nextFloat < chance. Snapshot dos drops; para cada ItemEntity original elegível cria rolls cópias de stack (20 extras, 21 incluindo original), não nova rolagem de loot. Exclui stack marcada ou tag apotheosis:cannot_be_duplicated ([cannot_be_duplicated.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/apotheosis/tags/item/cannot_be_duplicated.json): occultism:soul_shattered opcional, replace false). Reposiciona todos drops na vítima, velocidades x/z [-0.3,0.3), y [0.3,0.6); som/partículas sem dano. deathMark(LivingDeathEvent) LOW marca equipamento e capability ItemHandler.ENTITY modifiable de não Player sem opt-out. [ItemStackMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mixin/ItemStackMixin.java) marcador boolean em memória propagado por copy; limpeza LOWEST receiveCanceled no drops. Não é componente persistido; opt-out persistent data. Cancelamento/listeners podem mudar drops finais. Sem cooldown, mana, dano ou projétil próprio.

## Parâmetros por raridade

Chance / cópias extras por drop elegível.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"chance":{"min":0.02,"max":0.05,"step":0.005},"rolls":20} | 2%/20 | 3.5%/20 | 5%/20 | 8%/20 |
| mythic | {"chance":{"min":0.03,"max":0.06,"step":0.005},"rolls":20} | 3%/20 | 4.5%/20 | 6%/20 | 9%/20 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../MELEE-EFFECT-AFFIXES-8.8.0.md).
