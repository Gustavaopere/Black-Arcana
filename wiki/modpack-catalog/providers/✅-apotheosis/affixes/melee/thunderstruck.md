# Thunderstruck

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/thunderstruck; tipo apotheosis:thunderstruck; slot ability; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [thunderstruck.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/thunderstruck.json); blob Git SHA-1 `e762e8fce3f5b3217c4b2bf01cd4530ba0d86429`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

[ThunderstruckAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/ThunderstruckAffix.java) servidor e força local >=0.98. Consulta Level.getEntities(target,AABB(target.blockPosition()).inflate(6),CleavingAffix.cleavePredicate): caixa de bloco expandida 6 por eixo, não esfera; exclui alvo original pelo argumento, user, entidades não vivas e não LivingEntity. Animal somente se original Animal, aldeão somente se original AbstractVillager; se original Enemy exige Enemy; jogadores apenas se AdventureConfig.cleaveHitsPlayers (default false, "Cleave Players" servidor). Sem ordenação por distância, LOS ou filtro de equipe adicional. Para cada candidato cria user.damageSources().mobAttack(user), adiciona IS_LIGHTNING e BYPASSES_ARMOR, solicita hurt(src,StepFunction). [DamageSourceMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mixin/DamageSourceMixin.java) guarda extraTypes por instância e injeta is(TagKey) no retorno; não troca registry ID mob_attack por lightning_bolt. Não invoca raio físico, não garante bypass de outras mitigações; HP solicitado por candidato, não dano confirmado. Sem RNG, limite numérico de candidatos, cooldown próprio ou guarda explícita de recursão na classe. Atribuição user; listeners podem interferir. Sem projétil ou cast separado.

## Parâmetros por raridade

Dano solicitado em pontos HP por candidato.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"min":3,"max":6,"step":1} | 3 | 5 | 6 | 9 |
| mythic | {"min":4,"max":8,"step":1} | 4 | 6 | 8 | 12 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../MELEE-EFFECT-AFFIXES-8.8.0.md).
