# Reinforcing

## Contrato técnico estático — versão 8.9.0

Registry ID: `apotheosis:shield/mob_effect/reinforcing`; codec `apotheosis:mob_effect`. Artefato e revisão conforme [evidência compartilhada](../../../EVIDENCE-8.9.0-SHEARS-SHIELD-RELEASE-SOURCE.md); JAR físico observado anteriormente, não relido nesta sessão. SHA-256 do JSON: `25f7604ab871959174e944e1283c8ab6204859c76471af7a9612705a28909ec1` (igual às duas versões físicas registradas). Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

BLOCK_SELF: Resistance, Rare–Mythic, CD base 200 ticks, sem empilhamento próprio. Galvanizing declara exclusividade na seleção, não bloqueio global de efeito. Valores de raridade da ficha histórica preservados pelo recurso idêntico. Dano final condicionado ao pipeline nativo e AA.

Ver cadeia causal, condições, produtores/consumidores, limites de targeting, atribuição e persistência no dossiê acima. Tabelas históricas abaixo continuam aplicáveis aos recursos stock byte-idênticos; não se afirma equivalência integral do bytecode nem de datapacks alterados. Potenciais parâmetros de perks são apenas candidatos observáveis; sem hook mutador validado.

## Registro histórico preservado — versão 8.8.0

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/mob_effect/reinforcing; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:shield. Recurso minecraft:resistance. Peso 25 qualidade .1; exclusive_set vazio. [reinforcing.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/mob_effect/reinforcing.json); blob Git SHA-1 `62fa129eed56ea071a720da2fef027f063e34096`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Pipeline LivingShieldBlockEvent conforme dossiê, sem exigir bloqueio confirmado no listener do provider. BLOCK_SELF, stacking false; alvo usuário do escudo. [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) modifyAppliedDamage (Mojang getDamageAfterMagicAbsorb) testa !BYPASSES_EFFECTS e !BYPASSES_RESISTANCE; para A zero-based, ramo de Resistance usa max(0,D*(25-5*(A+1))/25) sobre D após armadura; A=0/1/2/3 reduz nominalmente 20/40/60/80% neste estágio. [LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch) registra redução MOB_EFFECTS no container; [LivingEntityMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java) pode adicionar Sundering ao valor antes do clamp. Não garante imunidade, redução universal ou bloqueio do ataque. Galvanizing declara exclusividade inversa na seleção. Sem incremento acumulativo próprio; merge nativo.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| rare | {"duration":{"min":120,"max":180,"step":20},"amplifier":0,"cooldown":200} | 120/0/200 | 160/0/200 | 180/0/200 | 240/0/200 |
| epic | {"duration":{"min":120,"max":200,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":200} | 120/0/200 | 160/0/200 | 200/1/200 | 280/2/200 |
| mythic | {"duration":{"min":160,"max":240,"step":20},"amplifier":{"min":0,"max":1,"step":0.5},"cooldown":200} | 160/0/200 | 200/0/200 | 240/1/200 | 320/2/200 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal.
CD, stacking, merge, persistência e gates conforme dossiê. Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
