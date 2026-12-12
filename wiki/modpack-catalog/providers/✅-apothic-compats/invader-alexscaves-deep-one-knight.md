# Invader Alexscaves Deep One Knight

**Estado:** ✅ contrato técnico estático N2 — perfil regular, melee e tridente vanilla, targeting e estado delimitados; Ancient condicionado. NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos ao source pinado (ver [inventário](SOURCE-ROSTER-0.2.4.2.md)), sem paridade de código compilado ou arquivo instalado presumida. Perfil de dados, não entidade ou magia nova. Target instalado Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`, publisher CF 8856293. [Artefato de auditoria 11202366754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754), hashes.txt e jar-entries.txt verificados nesta sessão: `com/github/alexmodguy/alexscaves/server/entity/living/DeepOneKnightEntity.class` e `data/alexscaves/loot_table/entities/deep_one_knight.json`. Existência não prova o binding de EntityType, categoria ou fórmula de atributos. Source pública de outra versão não é promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/deep_one_knight`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/deep_one_knight.json) blob `8a939eaff92f939a844f283148e0dbb85492a1c1`; codec `apotheosis:invader`, alvo `alexscaves:deep_one_knight`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_abyssal_chasm"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

#### apotheosis:uncommon

Chance de encantamento 0.25; níveis `{"primary":20,"secondary":12}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":20,"max":60}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.2}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.2,"max":0.4}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.3` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:rare

Chance de encantamento 0.35; níveis `{"primary":23,"secondary":15}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":40,"max":90}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.25}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.25,"max":0.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.4` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:epic

Chance de encantamento 0.6; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":80,"max":150}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.25,"max":0.4}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.5` |
| `minecraft:generic.armor` | `add_value` | `4` |
| `minecraft:generic.armor_toughness` | `add_value` | `10` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:mythic

Chance de encantamento 0.75; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":110,"max":180}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.7,"max":1.05}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.8` |
| `minecraft:generic.armor` | `add_value` | `10` |
| `minecraft:generic.armor_toughness` | `add_value` | `20` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

### Ancient — condicionado

ID `apothic_compats:alexscaves/ancient/deep_one_knight`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/ancient/deep_one_knight.json) blob `80450ae26e80c1926b4caad25931d8875c3dc4ca`; codec `apotheosis:invader`, alvo `alexscaves:deep_one_knight`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_abyssal_chasm"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

#### apotheosis:uncommon

Chance de encantamento 0.25; níveis `{"primary":20,"secondary":12}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":20,"max":60}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.2}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.2,"max":0.4}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.3` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:rare

Chance de encantamento 0.35; níveis `{"primary":23,"secondary":15}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":40,"max":90}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.25}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.25,"max":0.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.4` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:epic

Chance de encantamento 0.6; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":80,"max":150}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.25,"max":0.4}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.5` |
| `minecraft:generic.armor` | `add_value` | `4` |
| `minecraft:generic.armor_toughness` | `add_value` | `10` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:mythic

Chance de encantamento 0.75; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":110,"max":180}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.7,"max":1.05}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.8` |
| `minecraft:generic.armor` | `add_value` | `10` |
| `minecraft:generic.armor_toughness` | `add_value` | `20` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. Gatilho NATURAL/CHUNK_GENERATION de Monster original, contexto jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção de alvo pelo ID do JSON, createBoss converte para Mob. Peso efetivo max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats e pesos host. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente só se atributo presente, efeito chance default 1, amplifier zero-based; duração 6000 para Creeper, Integer.MAX_VALUE nos demais. Marcas apoth.boss/raridade, saúde max, gear e bonus loot do host; sem mana/charges próprios. Atributos base, owner, estado persistente e IA do target dependem da implementação exata, não inferidos. Não garantir dano/loot/spawn final.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host e Placebo, fórmulas e consumidores. JSON, registro, bases e consumidores da 1.0.10 comprovados pelos complementos. Não confundir loot resource com registry. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — registro, builders e consumidores parciais (10/12/2026)

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.DeepOneKnightEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores adicionais fechados nos complementos.

- Registro literal 775 e binding builder 558; categoria MONSTER, dimensão 1.15 × 2.5 blocos.
- Bases explícitas: MOVEMENT_SPEED .25; MAX_HEALTH 60; ATTACK_DAMAGE 5.
- Herda DeepOneBaseEntity; registerGoals instala DeepOneAttackGoal. addAdditionalSaveData/readAdditionalSaveData registram LastTridentUUID, e pickUpTrident() pode remover a entidade do tridente com DISCARDED. Consumidor base e ataque de tridente delimitados nos complementos; não assumir transferência de afixos.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Reprodução: JAR pinado e classes acima, mais consumidores nos complementos.

## Complemento — tridente e consumo de gear

[Consumidores comuns e proveniência](EVIDENCE-INVADERS-0.2.4.2.md#deep-ones--consumidores-compartilhados-no-artefato-complementar). startAttackBehavior: ramo ranged quando (distância >15 ou !melee) e mão não ORTHOLANCE; seta melee false, tenta recuperar tridente; senão mão TRIDENT, LoS e distância <35 inicia animação quando idle, após tick >8 seta melee true, lança e limpa a mão. Caso contrário navegação 1.2. throwTrident cria ItemStack TRIDENT novo, não copia stack/afixos da mão, owner this; velocidade 1.6, inaccuracy 14-4*difficultyId, mira Y + distância horizontal *.20000000298; solicita spawn e armazena UUID. pickUpTrident resolve UUID no servidor, ThrownTrident e distância <2 => novo stack TRIDENT na mão, descarte do projétil, stop navigation e limpeza do UUID; senão move 1.5. LastTridentUUID save/read. Não pressupor restituição de afixos/encantamentos do item original. finalizeSpawn natural não é chamado pelo createBoss do host. Melee scratch/bite nas mesmas janelas da variante regular, coeficiente 1; override checkAndDealMeleeDamage delega base e pode alterar melee via boolean aleatório independentemente de hurt aceito. Fronteiras compartilhadas e consumidor downstream do tridente delimitados nos complementos.

## Fechamento dos consumidores compartilhados — 10/12/2026

[ACWorldData, altar, Submarine e BubbledEffect](EVIDENCE-INVADERS-0.2.4.2.md#deep-ones--fechamento-das-fronteiras-compartilhadas-10122026), ZIP 16461689958, SHA-256 conferido. A reputação pertence ao save do mundo (clamp -100..100 em escrita); troca usa altar e tabela nativa; perigo/luzes do submarino e efeitos do InkBomb delimitados. Essas provas superam as pendências compartilhadas e de registro dos lotes anteriores. Não garantem QA física nem mutação segura.

A retenção específica do ThrownTrident foi resolvida abaixo.

## Fechamento — ThrownTrident 1.21.1 e limite de atributos

Revalidado o ZIP 16461689958 (SHA-256 a6717f8d7f2d9aa24595acfac8c9247d3a75793547dcdd33657d24bcceed56cd), hashes.txt confirma target CF8856293 SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c. `javap -p -s -c -constants` DeepOneKnightEntity.throwTrident(LivingEntity)V offsets 0–22 constrói ThrownTrident(Level,LivingEntity,ItemStack) com stack TRIDENT novo; 23–104 mira x/z diferença alvo-caster, y=getY(1/3) do alvo menos Y do projétil mais .20000000298023224 × distância horizontal; 134–151 ignora retorno addFreshEntity e armazena UUID mesmo sem confirmação de spawn. pickUpTrident()Z 0–128 resolve UUID no ServerLevel, distância <2 e tipo ThrownTrident, não exige owner igual; instala TRIDENT novo, remove DISCARDED e limpa UUID. Caso não resolvido retorna false sem limpar UUID. Não pressupor restituição de stack, afixos ou drop físico.

Fronteira vanilla: espelho decompilado de MC 1.21.1 (não fonte oficial nem igualdade binária local), [TridentEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/projectile/TridentEntity.java) blob 949d6b76623281c90f6bc21c7e6abf770bdadfef, classe equivalente a ThrownTrident, [PersistentProjectileEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/projectile/PersistentProjectileEntity.java) blob 286e330355dfe0a310465a667ac4793534fa4839 equivalente a AbstractArrow. NeoForge 21.1.250 revision 327897179428559b4dd7fd29ef3f9f83aa40452f: consulta ao path ThrownTrident.java.patch retornou 404; [AbstractArrow.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/projectile/AbstractArrow.java.patch) blob 38e7f69f2b70ecb42fd9057f4bd2e1d2fd0b6f6a adiciona EventHooks.onProjectileImpact antes da rota de hit/deflect; [Projectile.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/projectile/Projectile.java.patch) blob 5309585dd0e2cd2c547690019b9dd9c0195a8cf9 altera autorização de grief para owner não jogador. Verificação estática delimitada, não prova ausência de mixins/listeners de terceiros.

- Construtor nativo posiciona em eyeY-.1 e atribui owner; stack usada pelo tridente não é a arma original do mob. onEntityHit (Mojmap onHitEntity): base 8, fonte trident(projétil,owner ou próprio projétil), no ServerLevel processa EnchantmentHelper.getDamage/modifyDamage com stack do tridente. Marca dealtDamage antes de solicitar hurt. Só após aceito executa post-attack/knockback/hit em LivingEntity; Enderman aceito retorna antes dessas rotas. Ao final normal multiplica v por (-.01,-.1,-.01). Nenhuma leitura de ATTACK_DAMAGE do Knight nessa rota; os modificadores desse atributo do perfil afetam a rota melee, não a base 8 do tridente. Eventos AA podem ainda operar sobre a entidade direta Projectile/owner LivingEntity conforme evidência host; não afirmar valor líquido nem equivalência universal de gear.
- getEntityCollision retorna null depois de dealtDamage; inGroundTime>4 também seta dealtDamage. NBT adicional inclui DealtDamage, reconstitui Loyalty da stack na leitura, clamp 0..127; loyalty positivo com dealtDamage/noClip e owner válido produz retorno (v*.95 + direção normalizada*.05*loyalty, Y deslocado por .015*loyalty*deltaY); sem transferir enchantments do gear ao novo stack não presumir loyalty. Se owner inválido no ramo loyalty, descarte; drop condicionado a pickup permitido e servidor. age nativo descarta após life>=1200 quando chamado (não equivale a timeout incondicional de voo). Player collision limitada a owner ou owner ausente; recuperação especial do Knight acima é outra rota. Não inferir conservação de item ou marcas de invader por essa recuperação.

Contrato estático: targeting e estado compartilhado dos Deep Ones, atributos efetivos, melee, tridente e substituição do gear comprovados para o perfil regular. Custos/chance/cooldown do host; sem recurso próprio. Ancient condicionado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
