# Tyrannical — gema

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico gems; ID `apotheosis:core/tyrannical`; item e codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/tyrannical.json), Git blob SHA-1 `3b0b4dc6e8863183a1f300d7ff44e82087d7a364`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303 (modlist #30 22/09/2026); Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. JAR não relido; paridade binária não comprovada. [Dossiê](../../CORE-GEMS-8.8.0.md).

Peso 100, qualidade .1, constraints default vazio, min_purity cracked, unique true (rejeita inserção repetida desta gema no mesmo item se já houver instância válida). Não é restrição global por jogador. Categoria no namespace apotheosis; multi aplica ambas as linhas, não cria duas gemas.

## Ativação, custos e estado

Inserção SocketingRecipe/SocketHelper com slot vazio/inválido, categoria/pureza compatíveis e eventos de validação. Consumo nativo da gema na receita; helper cria cópia, não debita entrada diretamente. Componentes gem/purity/sockets/socketed_gems persistentes. Um bônus por categoria; pureza discreta, não StepFunction/nível de afixo. Gema solta não despacha bônus. [Cadeia causal](../../CORE-GEMS-8.8.0.md).

## Parâmetros stock

| Categoria | Recurso | Operação/unidade | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---:|---:|---:|---:|---:|---:|
| melee_weapon,trident | minecraft:generic.attack_knockback | ADD_VALUE | 0.5 | 1 | 1.5 | 2 | 3 | 3.5 |
| chestplate,leggings | minecraft:generic.armor_toughness | ADD_VALUE | 0.5 | 1 | 2 | 3 | 4 | 6 |
| shield | minecraft:generic.armor_toughness | ADD_MULTIPLIED_BASE | 0.05 | 0.15 | 0.225 | 0.3 | 0.375 | 0.5 |
| boots (multi) | minecraft:generic.max_health | ADD_MULTIPLIED_TOTAL | 0.05 | 0.075 | 0.125 | 0.175 | 0.225 | 0.4 |
| boots (multi) | apothic_attributes:life_steal | ADD_VALUE | -0.025 | -0.05 | -0.075 | -0.1 | -0.125 | -0.2 |
| bow | apothic_attributes:bleeding | D/A/CD | — | — | — | — | 160/0/40 | 160/1/40 |

D/A/CD = ticks/amplificador zero-based/ticks; — = inelegível, não zero. Valores de atributos são modificadores, não totais finais.

## Consumidores e condições

- **melee_weapon,trident / minecraft:generic.attack_knockback:** Ataque nativo usa atributo do atacante, força/direção e resistência do alvo, não todo impulso. [Consumidor](../../affixes/melee/attribute/forceful.md).
- **chestplate,leggings / minecraft:generic.armor_toughness:** AA default R=min(.02*T,.6) reduz eficácia de shred/pierce; não entra diretamente em a/(a+X), fórmula custom possível. [Consumidor](../../affixes/shield/attribute/steel_touched.md).
- **shield / minecraft:generic.armor_toughness:** AA default R=min(.02*T,.6) reduz eficácia de shred/pierce; não entra diretamente em a/(a+X), fórmula custom possível. [Consumidor](../../affixes/shield/attribute/steel_touched.md).
- **boots (multi) / minecraft:generic.max_health:** Altera teto de HP, não cura automaticamente o ganho; clamp/ajuste de HP do host. [Consumidor](../../affixes/armor/attribute/blessed.md).
- **boots (multi) / apothic_attributes:life_steal:** LivingDamageEvent.Post com directEntity LivingEntity e dano físico; L>.001 solicita heal(min(newDamage,preDamageHealth)*L), ainda sujeito a HEALING_RECEIVED. Base 0, [0,10]; valor negativo reduz agregado, não drena HP. [Consumidor](../../affixes/melee/attribute/vampiric.md).
- **bow / apothic_attributes:bleeding:** [MobEffectBonus.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) onProjectileImpact(GemInstance,Projectile,HitResult):void exige ENTITY LivingEntity e AbstractArrow; ARROW_TARGET aplica ao atingido. Snapshot apoth.source_weapon via AdventureEvents.fireProjectile, getGemInstances; impacto antes da confirmação de dano. CD por receptor+makeUniqueId (gem/grupo/índice), CDR e janela inclusiva conforme AbilityCooldowns. Stacking true: D candidato=max(atual,novo), A candidato=min(4,A_atual+1+A_novo); merge pode manter A maior anterior. CD iniciado após tentativa. applyEffect sem gate explícito de lado, diferente do afixo. Bleeding solicita 1+A HP quando duração restante %40==0, tipo bleeding bypass armor, owner getLastAttacker da vítima no tick. Sem RNG extra, área, mana ou novo cast. [Impacto](../../RANGED-AFFIXES-8.8.0.md).

Atributos passivos no portador conforme grupo de slots. Dano, cura, alcance, estado, owner e CD descritos onde aplicáveis. Sem AOE, summons, mana ou cast próprios. Custos de uso, mitigação e movimento são nativos; não duplicar pipeline.

## Validação

Reproduzir pela revisão, blob e mapa de pureza/categorias; seguir consumidores e dispatch. Configuração efetiva, extras de datapack, JAR e QA não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
