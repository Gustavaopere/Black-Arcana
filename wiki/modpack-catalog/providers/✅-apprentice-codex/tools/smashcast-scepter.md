# Smashcast Scepter

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:smashcast_scepter` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.smashcast_scepter`. **Interpretação funcional** — Cetro que combina um impacto em queda com uma tentativa de conjurar a magia inscrita.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`AttackEntityEvent` captura jogador do servidor, alvo vivo, cetro principal e queda D > 1,5 blocos, fora do chão e da água, sem voo de elytra ou Slow Falling. `canStartSmashcast` inicializa contêiner se faltar e aceita mesmo vazio. `LivingDamageEvent.Post` LOWEST exige ataque direto de jogador (PLAYER_ATTACK ou mensagem player), cetro ainda principal e alvo correspondente com diferença de até 1 tick. O ramo Epic Fight passa pela entrada distinta `registerEpicFightSmashcastImpact` com D fornecida pelo chamador e executa também efeitos pós-ataque de encantamentos.

`tryCastSmashSpell` exige magia real, sem CONTINUOUS e sem cast ou cooldown concorrente. Solicita início por SWORD na mão principal com nível ajustado e recarga habilitada, pedindo duração 0 para LONG aceito. Em Iron's Spells 3.16.4, `AbstractSpell.attemptInitiateCast` (BCI 39–164) submete a solicitação no servidor a `canBeCastedBy`, condições da magia e `SpellPreCastEvent`. O êxito inicia a conjuração. Em `castSpell` (55–225), `SpellOnCastEvent` fornece custo e nível. Com fonte que consome mana, fora de recast e respeitada a opção de criativo, o saldo vira `max(0, saldo − custo)` antes de `onCast`. A recarga depende da flag de execução, recast e opção de criativo. Alvo, dano, área e duração finais pertencem à magia executada.

## Efeitos, custos e parâmetros

Ataque +5, velocidade −3,4, encantabilidade 15. Para D não negativa, o adicional pedido é `4D` até 3 blocos, `12 + 2(D−3)` até 8, `22 + D−8` acima. O servidor soma `D × EnchantmentHelper.modifyFallBasedDamage(..., 0)`. A potência de magia recebe modificador transitório ADD_MULTIPLIED_TOTAL de `min(10, 0,10 × min(D,10) + 0,05 × max(0,D−10) + 0,02 × D × nível de Density)`. O multiplicador total isolado pode chegar a 11. Removido ao sair da tentativa, o bônus pode não existir em leituras tardias.

Mesmo se a tentativa falhar, o fluxo de impacto zera invulnerabilidade da vítima, aplica a rotina de proteção de queda por impulso e examina vivos fora o jogador na AABB 7 × 7 × 7 centrada na posição da vítima. Distância horizontal r em (0,0001, 3,5] recebe impulso radial `F = 0,7 × (1 − r/3,5)` e vertical `0,35F`. Sem filtro de aliança nessa consulta. O centro fica excluído pela distância. Tremor e som são feedback.

## Autoria, estado e sincronização

Uma posição de magia substituível no stack. Mapas em memória por ServerLevel associam UUID do atacante ao alvo e queda. O Post remove a reserva antes de conferir o alvo. LevelTick.Post limpa dados antigos. Epic Fight limita o adicional ao par atacante e alvo por tick, e conjuração, efeitos e impulso ao atacante por tick. O servidor sinaliza movimento por hurtMarked.

## Interoperabilidade

Uma perk de raio em `applyAreaKnockback` precisa preservar limites de PvP. Mastery distingue o impacto aceito da magia e não multiplica crédito pelas entidades deslocadas. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/smashcastscepter/SmashcastScepter.java) · `registry.ItemRegistry.<clinit>` BCI 2228–2239 para `SMASHCAST_SCEPTER`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.smashcastscepter.SmashcastScepter` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `SmashcastScepter` · `boolean isSmashAttack(LivingEntity)` · BCI 0–51
- `SmashcastScepter` · `float calculateBaseSmashBonusDamage(float)` · BCI 0–53
- `SmashcastScepter` · `double calculateSmashSpellPowerMultiplier(ItemStack, float)` · BCI 0–65
- `SmashcastScepter` · `boolean tryCastSmashSpell(Player, ItemStack, float)` · BCI 0–275
- `SmashcastScepterAttackEvent` · `void onLivingDamage(LivingDamageEvent$Post)` · BCI 0–129
- `SmashcastScepterAttackEvent` · `float registerEpicFightSmashcastImpact(ServerPlayer, LivingEntity, DamageSource, float)` · BCI 0–252
- `SmashcastScepterAttackEvent` · `void applyAreaKnockback(ServerPlayer, LivingEntity)` · BCI 0–189

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar quedas de 1,5, 3, 8 e 10 blocos, magia recusada, dois alvos em um tick e aliados.
