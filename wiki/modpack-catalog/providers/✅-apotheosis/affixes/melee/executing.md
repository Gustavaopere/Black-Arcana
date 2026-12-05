# Executing

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/executing, codec apotheosis:executing. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/executing.json; SHA-256 atual 82c6b304811b912ebb99969d2b1374fb884167cb101e6f0b441a83a4cb0d42ad, histórico 82c6b304811b912ebb99969d2b1374fb884167cb101e6f0b441a83a4cb0d42ad; JSON semanticamente igual. Definição stock: {"categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "ability", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "type": "apotheosis:executing", "values": {"apotheosis:epic": {"max": 0.2, "min": 0.1}, "apotheosis:mythic": {"max": 0.25, "min": 0.15}}}.

Epic/Mythic, ability. doPostAttack (0–194): força local >=.98, alvo LivingEntity servidor não deadOrDying, H/Hmax estritamente abaixo do limiar Epic .10–.20, Mythic .15–.25, passo .01, L=2 .30/.35. Sem RNG. Fonte apotheosis:execute via vítima.damageSources().source(key,user), direct e causing user, exhaustion100/scaling never. LivingEntityInvoker.callCheckTotemDeathProtection: se true interrompe execução; host verifica bypasses_invulnerability, totem nas mãos, onLivingUseTotem, consome 1 se aceito, HP=1 e efeitos nativos. Apotheosis adiciona execute a bypasses_armor/effects/enchantments, não a bypasses_invulnerability. Sem totem aceito: som se presente, setLastHurtByMob(user), setLastHurtByPlayer se Player, CombatTracker.recordDamage(source,99999), setHealth(0), die(source). 99999 é registro, não hurt nem perda de HP quantificada. Não passa por shield, Incoming/Pre/Post ou mitigação normal. die chama onLivingDeath antes de marcar dead e produzir loot; pode cancelar, não reverte automaticamente setHealth(0). Sem garantia de morte inevitável, sem AOE/CD/mana/projétil próprio.

Produtores, consumidores, condições, fórmulas, autoria, estado, targeting e limites no [dossiê físico](../../EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md) e [delta compartilhado](../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast ou mana próprios; cooldown e efeitos conforme acima, custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/executing; tipo apotheosis:executing; slot ability; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [executing.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/executing.json); blob Git SHA-1 `ade38c2cd73d5345661d12c265a4f40be4229883`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

[ExecutingAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/ExecutingAffix.java) servidor, força local >=0.98, LivingEntity não deadOrDying, HP/maxHP estritamente menor que limiar StepFunction, sem RNG. DamageSource apotheosis:execute com user; [execute.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/apotheosis/damage_type/execute.json) exhaustion 100, scaling never. callCheckTotemDeathProtection(src): se true não executa ramo de morte; se false, som de morte quando presente, setLastHurtByMob(user), setLastHurtByPlayer se Player, CombatTracker.recordDamage(src,99999), setHealth(0), die(src). 99999 é registro de combate, não chamada hurt nem dano real. Rota direta não passa pelo pipeline comum de mitigação/dano; die tem eventos host, inclusive LivingDeathEvent cancelável ([LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch)); não garantir morte sob listeners. Sem projétil, AOE, mana ou cooldown próprio; custos do ataque base permanecem.

## Parâmetros por raridade

Limiar de HP em %.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"min":0.1,"max":0.2} | 10% | 15% | 20% | 30% |
| mythic | {"min":0.15,"max":0.25} | 15% | 20% | 25% | 35% |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../MELEE-EFFECT-AFFIXES-8.8.0.md).
