# Craig — Elite

**⚠️ Contrato técnico parcial — Apotheosis 8.8.0.**

## Identidade e proveniência

Cabra transformada em elite com vida e tamanho ampliados, acompanhada de uma ovelha. Registry apothic_elites; codec apotheosis:elite; ID `apotheosis:overworld/craig`. [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/overworld/craig.json), SHA-1 blob `23fb1ca67a491f97be1c7a4f292c50f28b34bc01`. JAR declarado Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte pinada; sem releitura física. [Dossiê compartilhado](../ELITES-8.8.0.md).

## Ativação e targeting

Tipos Minecraft: goat. Overworld; apenas Pinnacle; exclui spawn_egg. Pesos explicitamente definidos em cada tier elegível: weight 100, quality 0.1. Chance stock condicional à seleção e condições: 0.005 (0.5% nominal), comparação inclusiva; não é taxa absoluta de spawn. Sem nova seleção quando condição falha. Gatilho em dois eventos conforme dossiê; finalize=false default. Não há custo de mana, cast ativo ou cooldown próprio.

## Efeitos e parâmetros

max_health ADD_VALUE 4096; attack_damage ADD_MULTIPLIED_TOTAL 4–10; knockback_resistance ADD_VALUE 1; scale ADD_VALUE 3. Valores são modificadores solicitados, não totais nem clamps comprovados. Gear sets: pinnacle: #pinnacle_melee. Chance de afixo: default de AffixData não comprovado. Chance de encantamento / níveis primário e secundário: 100% / 100 e 100. Fire Resistance e Glowing, amplifier declarado 1; duração solicitada Integer.MAX_VALUE, chance default não confirmada. NBT IsScreamingGoat=1, HasLeftHorn=1, HasRightHorn=0; uma ovelha auxiliar com CustomName jeb_ em x+0.5, y, z+0.5. Não há dano/projétil próprio declarado no perfil; os ataques herdados e equipamento ainda precisam de fechamento causal.

## Estado e interoperabilidade

ApothMobEvents.trySpawnElite/delayedEliteMobs e Elite.transformMiniboss/initElite são pontos observáveis para pesos, chances, atributos, equipamento e entidades auxiliares. UUID do jogador é contexto de geração, não prova de owner. Marca apoth.miniboss muda de string para boolean após init; PLAYER_KEY não removida por initElite. Persistência host e atribuição de dano ainda não verificadas. NO_MUTATION, fail-closed.

## Validação e pendências

JSON e EliteProvider.generate confrontados com consumidores compartilhados. Lacunas materiais: Clamps e consumidores host de vida, escala, ataque, efeito e knockback; leitura efetiva do CustomName; defaults Placebo. Sem certificação nova, hook NOT_VERIFIED, QA NOT_TESTED.

## Consumidores complementados

AffixData.DEFAULT=-1 impede afixo próprio; o RNG ainda é consultado. ChancedEffectInstance default chance=1, ambient=true, visible=false; Fire Resistance e Glowing amplifier 1, duração solicitada Integer.MAX_VALUE. Modificadores permanentes, discretização 0.01 nos intervalos. Na referência vanilla, max_health clamp 1024 (base cabra 10 +4096 excede teto), attack_damage clamp 2048 e knockback_resistance clamp 1; scale [0.0625,16]. Sem alterações adicionais, escala base 1 +3 =4 e ataque de adulto base 2 vezes 5–11 =10–22, não dano final garantido. GoatEntity lê IsScreamingGoat, HasLeftHorn, HasRightHorn. Consultar [complemento compartilhado](../ELITES-8.8.0.md#complemento-causal--placebo-992-aa-2101-e-fronteira-host-1211). Ainda falta fechar ram/consumidor de ataque, CustomName da ovelha e gear sets; limites vanilla não equivalem ao modpack efetivo.
