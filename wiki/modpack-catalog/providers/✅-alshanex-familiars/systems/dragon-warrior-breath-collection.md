# Dragon Warrior Breath Collection

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.DragonWarriorPetEntity.mobInteract(Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResult;`.

Interação com GLASS_BOTTLE (@2–13); servidor verifica breathCooldown > 0 e retorna FAIL se ativo (@17–33). Caso contrário reduz stack em 1, cria DRAGON_BREATH, tenta inserir no inventário e, se falhar, chama player.drop(stack,false). Grava cooldown 100 ticks e toca BOTTLE_FILL_DRAGONBREATH (@38–86). Retorna sidedSuccess; outros itens delegam ao super. Não há teste de identidade do dono nem exceção de criativo neste ramo.

## Parâmetros, custos, targeting e integração

Custo: uma garrafa; produto uma unidade de dragon breath; cooldown próprio da entidade. tick() decrementa contador positivo somente no servidor (@5–28); SHA-256 do corpo fd2104a0e19b1a53d69bdf9c09f72699c75e5ac83559aae24a58b5757378694b. Persistência do contador não demonstrada; não confundir com cooldown do jogador. QA: jogadores distintos, inventário cheio, criativo, unload. Sem mana explícita.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`; corpo JVM SHA-256 `1f073bd67c13d8c55e1d38be68e3320183ce7b3c0e5644eb9e8e309937c53871`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
