# Thunderstruck

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/thunderstruck, codec apotheosis:thunderstruck. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/thunderstruck.json; SHA-256 atual a3e9a42078ba30f60f2e56188dc1b239774da08a0b670d28b43506042a012dff, histórico a3e9a42078ba30f60f2e56188dc1b239774da08a0b670d28b43506042a012dff; JSON semanticamente igual. Definição stock: {"categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "ability", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "type": "apotheosis:thunderstruck", "values": {"apotheosis:epic": {"max": 6.0, "min": 3.0, "step": 1.0}, "apotheosis:mythic": {"max": 8.0, "min": 4.0, "step": 1.0}}}.

Epic/Mythic ability. doPostAttack (0–145): servidor do user, força local >=.98, AABB do bloco do alvo inflada6, CleavingAffix.cleavePredicate. Para cada candidato sem cap numérico explícito/RNG, mobAttack(user), adiciona IS_LIGHTNING e BYPASSES_ARMOR via DamageSourceExtension.addTag, hurt(source,getTrueLevel), ignora retorno. Epic3–6 HP passo1, Mythic4–8, L=2 9/12, por candidato antes de mitigação. ID permanece minecraft:mob_attack, direct/causing user, não LightningBolt nem raio físico. DamageSourceMixin tags exatas por instância sem expansão recursiva: pode acionar Grounded, não torna automaticamente mob_attack não físico. AA consulta neoforge:is_physical e is_non_physical; efeitos físicos stock ainda possíveis sob seus gates. Ignora armadura, não toda mitigação. Não invoca explicitamente helper post-attack ou Player.attack por candidato; sem guarda local de recursão, não presumir recursão infinita. Sem CD/mana/projétil próprio.

Produtores, consumidores, condições, fórmulas, autoria, estado, targeting e limites no [dossiê físico](../../EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md) e [delta compartilhado](../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast ou mana próprios; cooldown e efeitos conforme acima, custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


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
