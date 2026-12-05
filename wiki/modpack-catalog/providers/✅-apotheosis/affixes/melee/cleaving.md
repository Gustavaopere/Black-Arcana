# Cleaving

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/cleaving, codec apotheosis:cleaving. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/cleaving.json; SHA-256 atual 4a0a546f9004f358ba8575a5d4ea8c9ed63fb0a0d731dc910786a65ea2c4157a, histórico 4a0a546f9004f358ba8575a5d4ea8c9ed63fb0a0d731dc910786a65ea2c4157a; JSON semanticamente igual. Definição stock: {"definition": {"affix_type": "ability", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "type": "apotheosis:cleaving", "values": {"apotheosis:epic": {"chance": {"max": 0.5, "min": 0.3, "step": 0.05}, "targets": {"max": 5.0, "min": 2.0, "step": 1.0}}, "apotheosis:mythic": {"chance": {"max": 0.6, "min": 0.4, "step": 0.05}, "targets": {"max": 6.0, "min": 3.0, "step": 1.0}}}}.

Epic/Mythic, ability, LootCategory.isMelee (melee_weapon/trident). doPostAttack (0–183): força local >=0.98 (float convertido a double), servidor, guarda estática cleaving falsa; ativa guarda antes de RNG, nextFloat do level do user estritamente <chance, exige Player. Consulta target.level.getEntities com alvo original excluído e AABB do bloco inflada 6 por eixo, predicado abaixo. Sem ordenação por distância; até getTargets tentativas (getInt), seta attackStrengthTicker=300 e chama Player.attack(candidate), decrementa mesmo sem sucesso. Ataque nativo não revalida pacote handleInteract/reach, mas preserva eventos, defesa, custos e condições de Player.attack; outros callbacks podem ocorrer, guarda não abrange outros afixos. Limpa guarda no fluxo normal, sem finally. Não copia dano original nem garante sucesso. Epic chance .30–.50/passo .05 e 2–5 alvos/passo1; Mythic .40–.60 e 3–6; L=2 .70/8 e .80/9. Sem CD ou mana próprios.

Produtores, consumidores, condições, fórmulas, autoria, estado, targeting e limites no [dossiê físico](../../EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md) e [delta compartilhado](../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast ou mana próprios; cooldown e efeitos conforme acima, custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/cleaving; tipo apotheosis:cleaving; slot ability; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [cleaving.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/cleaving.json); blob Git SHA-1 `38e8cac4d2117d422cb6c7906679e09fde3b496e`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

[CleavingAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/CleavingAffix.java) aceita LootCategory.isMelee() (melee_weapon/trident; [LootCategory.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/LootCategory.java)). Servidor, getLocalAtkStrength(user)>=0.98 e guarda estática cleaving falsa. Guarda true antes do RNG, false no retorno normal (não finally); nextFloat < chance e user Player. Consulta Level.getEntities(target,AABB(target.blockPosition()).inflate(6),CleavingAffix.cleavePredicate): caixa de bloco expandida 6 por eixo, não esfera; exclui alvo original pelo argumento, user, entidades não vivas e não LivingEntity. Animal somente se original Animal, aldeão somente se original AbstractVillager; se original Enemy exige Enemy; jogadores apenas se AdventureConfig.cleaveHitsPlayers (default false, "Cleave Players" servidor). Sem ordenação por distância, LOS ou filtro de equipe adicional. Até getInt(targets) candidatos: attackStrengthTicker=300, player.attack(e), decrementa contador por tentativa, não sucesso. Dano, crítico, defesa, cancelamento, desgaste, sweep e efeitos são nativos, não cópia fixa do dano original. Guarda apenas Cleaving; outros callbacks podem ocorrer. Sem cooldown, mana ou projétil próprios; custos de ataques nativos permanecem.

## Parâmetros por raridade

Chance / máximo de tentativas.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"chance":{"min":0.3,"max":0.5,"step":0.05},"targets":{"min":2,"max":5,"step":1}} | 30%/2 | 40%/4 | 50%/5 | 70%/8 |
| mythic | {"chance":{"min":0.4,"max":0.6,"step":0.05},"targets":{"min":3,"max":6,"step":1}} | 40%/3 | 50%/5 | 60%/6 | 80%/9 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../MELEE-EFFECT-AFFIXES-8.8.0.md).
