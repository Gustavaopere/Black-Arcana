# Haunted · parcela condicional de Malum

**Tipo de dano e reação ao ataque** · `apprenticecodex:haunted_bonus`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** O Codex pode pedir uma segunda parcela de dano em um ataque direto elegível. Esse comportamento depende de Malum.

## Ativação e consumidores

`MalumHauntedDamageHandler.onLivingDamage(LivingDamageEvent.Post)` em prioridade `LOWEST` exige o mod carregado, servidor, novo dano positivo e vítima que ainda não esteja morta ou morrendo. `resolveAttacker` busca causador vivo ou, na ausência dele, entidade direta viva. `isDirectWeaponAttack` ainda exige que as duas referências sejam o mesmo atacante e que a fonte seja `PLAYER_ATTACK`, `MOB_ATTACK` ou tenha mensagem `player`. Um projétil de outro executor não cumpre a identidade dupla.

`MalumCompatibility.getHauntedLevel` lê `malum:haunted` na mão principal atual se o item estiver em `#malum:magic_capable_weapon`. O recurso do Codex contribui com 29 entradas, sujeitas à composição de tags.

## Parâmetros e custos

Para nível L > 0 pede `hurt` de L na mesma vítima com `apprenticecodex:haunted_bonus`. O [Malum 1.8.2](https://modrinth.com/mod/jgzwYsAN/version/BIbVs1fo) declara nível máximo 2, custo de bigorna 3, exclusão com `malum:animated` e atributo próprio `lodestone:magic_damage`, `ADD_VALUE` linear de 1 por nível em `data/malum/enchantment/haunted.json`. O handler do Codex não recalcula esse atributo e não impõe novo limite superior. O pedido extra não consome mana, nem inicia cast, área, busca ou cooldown.

## Autoria e ciclo de vida

Constrói a fonte com atacante nos dois papéis. A classe recusa a própria chave de dano e reentrada com profundidade positiva em `ThreadLocal`. Incrementa antes da chamada e reduz em `finally`. A guarda é transitória e não é uma imunidade persistente da vítima.

## Contrato de integração

Para Mastery, associar a reação ao golpe original e medir a aceitação de cada parcela. O evento pós-dano original não confirma aceitação do bônus e a tag sozinha não valida o ramo. Evitar atribuir a um feitiço do Iron’s só porque o item oferece magia. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[MalumHauntedDamageHandler](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/malum/MalumHauntedDamageHandler.java) · `ca7dc5c934ded87c` · [MalumCompatibility](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/malum/MalumCompatibility.java) · `685d519db6816f6c` · [CombatTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/CombatTools.java) · `f292b25c085ba664`

- `data/apprenticecodex/damage_type/haunted_bonus.json` · SHA-256 `1ccbec01812564ae8881e4f0bfe6b5f87e11cd100298a8d5081a2a640d8cd1ea`
- `data/malum/tags/item/magic_capable_weapon.json` · SHA-256 `d610f249f469e83edbb4b7075a8aab9086b507c1bed2881b1759830ec997cc5b`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.compat.malum.MalumHauntedDamageHandler`

**NÃO VERIFICADO em jogo.** Comparar níveis 0, 1 e 2 com ataque letal, direto ou indireto, invulnerabilidade e outra fonte que modifique o evento.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
