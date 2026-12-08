# Warlord — gema

**✅ Contrato técnico estático — fonte da release 8.9.0, sem paridade binária comportamental comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

JAR anteriormente identificado: `Apotheosis-1.21.1-8.9.0.jar`, SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. [JSON da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/gems/core/warlord.json), blob `c203dd177f0094459cb62b52118f48598bef47b9`, igual ao histórico. AA 2.11.0, Placebo 9.9.4. A modlist publicada ainda indica 8.8.0; identidade física prévia, sem nova inspeção. [Evidências e delta por classe](../../GEMS-CORE-8.9.0.md).

Crit damage, HP, ataque e Strength: consumidores mantidos. ARROW_SELF resolve owner vivo no impacto de AbstractArrow com alvo vivo, não é bônus concedido no disparo nem em todo impacto. Antigravidade nova não muda o mapa desta gema.

Os parâmetros e as cadeias históricas abaixo foram confrontados com as alterações das releases fixadas e permanecem aplicáveis no recorte delimitado, com as ressalvas acima e no dossiê. As URLs e hashes da seção histórica não identificam o JAR atual. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`.


## Identidade e proveniência

Registry dinâmico gems; ID `apotheosis:core/warlord`; item e codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/warlord.json), Git blob SHA-1 `c203dd177f0094459cb62b52118f48598bef47b9`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303 (modlist #30 22/09/2026); Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. JAR não relido; paridade binária não comprovada. [Dossiê](../../CORE-GEMS-8.8.0.md).

Peso 100, qualidade .1, constraints default vazio, min_purity cracked, unique false. Não é restrição global por jogador. Categoria no namespace apotheosis; multi aplica ambas as linhas, não cria duas gemas.

## Ativação, custos e estado

Inserção SocketingRecipe/SocketHelper com slot vazio/inválido, categoria/pureza compatíveis e eventos de validação. Consumo nativo da gema na receita; helper cria cópia, não debita entrada diretamente. Componentes gem/purity/sockets/socketed_gems persistentes. Um bônus por categoria; pureza discreta, não StepFunction/nível de afixo. Gema solta não despacha bônus. [Cadeia causal](../../CORE-GEMS-8.8.0.md).

## Parâmetros stock

| Categoria | Recurso | Operação/unidade | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---:|---:|---:|---:|---:|---:|
| melee_weapon,bow | apothic_attributes:crit_damage | ADD_MULTIPLIED_BASE | 0.1 | 0.2 | 0.35 | 0.45 | 0.55 | 0.7 |
| chestplate | minecraft:generic.max_health | ADD_MULTIPLIED_BASE | 0.05 | 0.1 | 0.15 | 0.2 | 0.25 | 0.35 |
| helmet | minecraft:generic.attack_damage | ADD_MULTIPLIED_TOTAL | 0.05 | 0.1 | 0.125 | 0.15 | 0.175 | 0.225 |
| trident | minecraft:strength | D/A/CD | — | — | — | — | 200/0/40 | 200/1/40 |

D/A/CD = ticks/amplificador zero-based/ticks; — = inelegível, não zero. Valores de atributos são modificadores, não totais finais.

## Consumidores e condições

- **melee_weapon,bow / apothic_attributes:crit_damage:** AA base 1.5 [1,100], loop crítico aditivo e K*=.85; vanillaCritDmg usa max(multiplicador anterior,K) no crítico vanilla. [Consumidor](../../affixes/melee/attribute/lacerating.md).
- **chestplate / minecraft:generic.max_health:** Altera teto de HP, não cura automaticamente o ganho; clamp/ajuste de HP do host. [Consumidor](../../affixes/armor/attribute/blessed.md).
- **helmet / minecraft:generic.attack_damage:** Atributo de ataque do portador, não dano universal de projétil. Jogador base 1, registro base 2, faixa [0,2048]; força de ataque, críticos e mitigação são etapas posteriores. [Consumidor](../../affixes/melee/attribute/violent.md).
- **trident / minecraft:strength:** [MobEffectBonus.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) onProjectileImpact(GemInstance,Projectile,HitResult):void exige ENTITY LivingEntity e AbstractArrow; ARROW_SELF exige owner atual LivingEntity e aplica ao owner. Snapshot apoth.source_weapon via AdventureEvents.fireProjectile, getGemInstances; impacto antes da confirmação de dano. CD por receptor+makeUniqueId (gem/grupo/índice), CDR e janela inclusiva conforme AbilityCooldowns. Stacking true: D candidato=max(atual,novo), A candidato=min(5,A_atual+1+A_novo); merge pode manter A maior anterior. CD iniciado após tentativa. applyEffect sem gate explícito de lado, diferente do afixo. Strength ADD_VALUE +3*(A+1) no ATTACK_DAMAGE, sem dano direto. Sem RNG extra, área, mana ou novo cast. [Impacto](../../RANGED-AFFIXES-8.8.0.md).

Atributos passivos no portador conforme grupo de slots. Dano, cura, alcance, estado, owner e CD descritos onde aplicáveis. Sem AOE, summons, mana ou cast próprios. Custos de uso, mitigação e movimento são nativos; não duplicar pipeline.

## Validação

Reproduzir pela revisão, blob e mapa de pureza/categorias; seguir consumidores e dispatch. Configuração efetiva, extras de datapack, JAR e QA não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
