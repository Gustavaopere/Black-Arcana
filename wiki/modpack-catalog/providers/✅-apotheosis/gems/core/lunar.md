# Lunar — gema

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** A versão 8.8.0 mantém cold_damage também no tridente; anti_gravity_arrow no arco/tridente é delta histórico 8.9.0. [Reconciliação e consumidores](../../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova equivalência binária, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico gems; ID `apotheosis:core/lunar`; item e codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/lunar.json), Git blob SHA-1 `f17e97b3a8d9a6b25b50439939245ac57f062980`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303 (modlist #30 22/09/2026); Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. JAR não relido; paridade binária não comprovada. [Dossiê](../../CORE-GEMS-8.8.0.md).

Peso 100, qualidade .1, constraints default vazio, min_purity cracked, unique false. Não é restrição global por jogador. Categoria no namespace apotheosis; multi aplica ambas as linhas, não cria duas gemas.

## Ativação, custos e estado

Inserção SocketingRecipe/SocketHelper com slot vazio/inválido, categoria/pureza compatíveis e eventos de validação. Consumo nativo da gema na receita; helper cria cópia, não debita entrada diretamente. Componentes gem/purity/sockets/socketed_gems persistentes. Um bônus por categoria; pureza discreta, não StepFunction/nível de afixo. Gema solta não despacha bônus. [Cadeia causal](../../CORE-GEMS-8.8.0.md).

## Parâmetros stock

| Categoria | Recurso | Operação/unidade | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---:|---:|---:|---:|---:|---:|
| melee_weapon,trident | apothic_attributes:cold_damage | ADD_VALUE | 1 | 1.5 | 2.5 | 4 | 6 | 8 |
| chestplate,leggings | minecraft:generic.gravity | ADD_MULTIPLIED_TOTAL | -0.1 | -0.25 | -0.45 | -0.65 | -0.85 | -1.04 |
| boots | neoforge:swim_speed | ADD_MULTIPLIED_BASE | 0.1 | 0.2 | 0.3 | 0.45 | 0.6 | 0.8 |

D/A/CD = ticks/amplificador zero-based/ticks; — = inelegível, não zero. Valores de atributos são modificadores, não totais finais.

## Consumidores e condições

- **melee_weapon,trident / apothic_attributes:cold_damage:** AA meleeDamageAttributes LOWEST: servidor, alvo vivo, directEntity LivingEntity, dano físico, noRecurse. AuxDmgTracker exige dano>.001 e força>=.55, solicita atributo*força com redução em sweep; fonte cold_damage com atacante, bypass armor/magic. Após hurt true, Slowness D=int(min(150,15*dmg)), A=max(0,log2(round(dmg/5))); dmg solicitado, não delta de HP. Tracker por tipo restaura invulTime/lastHurt. [Consumidor](../../affixes/melee/attribute/glacial.md).
- **chestplate,leggings / minecraft:generic.gravity:** Gravidade efetiva e ajuste de queda; m=-1.04 corresponde a fator -0.04 antes de clamp, não comprova voo controlado. [Consumidor](../../affixes/armor/attribute/gravitational.md).
- **boots / neoforge:swim_speed:** NeoForge multiplica aceleração aquática no ramo travel, não velocidade final universal. [Consumidor](../../affixes/armor/attribute/aquatic.md).

Atributos passivos no portador conforme grupo de slots. Dano, cura, alcance, estado, owner e CD descritos onde aplicáveis. Sem AOE, summons, mana ou cast próprios. Custos de uso, mitigação e movimento são nativos; não duplicar pipeline.

## Validação

Reproduzir pela revisão, blob e mapa de pureza/categorias; seguir consumidores e dispatch. Configuração efetiva, extras de datapack, JAR e QA não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Histórico comparativo — contrato 8.9.0

A seção acima é o contrato ativo (8.8.0). Para a versão 8.9.0, ver [proveniência, callbacks e evidências](../../GEMS-LUNAR-MAGESLAYER-8.9.0.md). Os mapas numéricos históricos de cold_damage, gravity e swim_speed permanecem, mas cold_damage agora é apenas melee_weapon, não trident. Bow/trident recebem anti_gravity_arrow a partir de Flawless, sem escala de potência. No AbstractArrow, o disparo desativa gravidade e grava gameTime; impacto restaura gravidade, e tick servidor restaura quando speed² < 0.0001 ou elapsed >= 600 ticks. Se já tem gravidade, limpa marker. Não aumenta velocidade nem altera dano, não garante alcance e não possui cooldown/mana próprio. Inserção e munição são custos nativos. Estado, owner, snapshot, precedência e risco de sobrescrever noGravity de terceiros: dossiê. Fonte fixada `7dd7cec26830074f1745529eb8f1f533092733d0`, SHA-1 da release `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; sem nova paridade binária, NO_MUTATION / NOT_TESTED.
