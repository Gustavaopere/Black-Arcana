# Combat Tools · atribuição e dano de magia

**Sistema compartilhado · chave documental** · `apprenticecodex:combat_damage`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Este fluxo separa dano escolar de item, dano de feitiço e valor sem escala adicional do Codex. O tipo da fonte por si não identifica qual método foi chamado.

## Ativação e consumidores

`CombatTools.applySpellDamage` entrega o `AbstractSpell` e a escola a `applyDamageInternal`. `applyDamage` entrega só a escola e não passa um feitiço. `applyUnscaledDamage` usa outra rota, sem a escala de resistência, invocação ou Multicast desta rotina. As variantes padrão protegem o próprio autor e aliados. O caminho explícito de feitiço e o sem escala rejeitam lado cliente, valor não finito ou não positivo. O primeiro teste está condicionado a `spell != null` no fluxo compartilhado.

`resolutePartEntity` resolve a entidade da parte. `resolveDamageOwner` parte de `source.getEntity()`. Para `CombatOwnerUuidSource` com UUID consulta o jogador no servidor, podendo obter nulo. Para `IMagicSummon` e `Projectile` percorre invocador e dono recursivamente. Sem dono, `isProtectedCombatTarget` retorna falso, o que não basta para autorizar PvP. A política decide autodano. A rotina protege mesmo veículo raiz, entidade pertencente ao autor e jogador a quem o autor não pode ferir. Para times aliados no placar consulta fogo amigo. Nos demais casos considera aliança nos dois sentidos.

## Parâmetros e custos

Sobre um ser vivo, `MulticastEchoStaffAttackHandler.adjustCombatDamage` vem antes do evento. Só o caminho com spell cria `ApprenticeSpellDamageSource` e `SpellDamageEvent` (@115). Cancelamento (@144) ou quantia inválida restaura a invulnerabilidade anterior e devolve falso. A quantia aceita (@182) ainda pode ser multiplicada por `SUMMON_DAMAGE` se a fonte tiver a tag de invocação e o causador vivo possuir o atributo. Esta leitura usa o causador da fonte, separada do dono resolvido para proteção.

`getResistAttribute` (@270) calcula `R = SPELL_RESIST × resistênciaDaEscola`, usando fator escolar 1 quando a escola é nula. No Iron’s 3.16.4, `io.redspace.ironsspellbooks.api.util.Utils.softCapFormula(D)D` @0–25 devolve R até 1,5 e `2 − 0,25/(R − 1)` acima disso. O fator aplicado à quantia é `2 − softCapFormula(R)`. Para R = 1, 1,5 e 2, uma parcela de 12 pede 12, 6 e 3 antes das defesas do host. Valores são convertidos a float. Não há alcance, mana ou cooldown próprios. Cada produtor escolhe a geometria e o [multiplicador anterior](damage-multipliers.md).

`hurtCombatTarget` usa a cabeça se o alvo resolvido for o dragão. Com Epic Fight ou EFN, a rota viva trata exceção da chamada como falha. Se o golpe entrou e a correção de Multicast pediu ignorar i-frames, grava `postHitIframeTicks`. Para alvo não vivo, ajusta Multicast e chama `hurtCombatTarget` sem o bloco de evento e resistência dos vivos.

## Autoria e ciclo de vida

O envelope de magia delega identidade, tags e entidade direta à fonte original. Preserva causador nulo e copia parâmetros de roubo de vida, fogo, congelamento e invulnerabilidade quando a fonte já é `SpellDamageSource`. `NO_KNOCKBACK` marca o próximo recuo antes de ferir e limpa em `finally`. `KnockbackControlEvent.onKnockback` cancela a marca de próximo recuo em até dez ticks inclusive, removendo-a ao examinar. A proteção do [Bulwark](../equipment/bulwark-greatshield.md) para todo o tick tem prioridade e também é consultada pelo mixin de empurrão. São mapas temporários com chaves fracas.

## Contrato de integração

`SpellDamageEvent` é observável antes da resistência. Seu valor não confirma perda de vida. Separar causador, entidade direta e dono para deduplicar Mastery e não aplicar um modificador novamente no evento posterior. As 69 fontes e tags estão no [mapa de componentes](../EXACT-1.0.1.1-N2-COMPONENTS.md). O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[CombatTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/CombatTools.java) · `f292b25c085ba664` · [ApprenticeSpellDamageSource](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/damage/ApprenticeSpellDamageSource.java) · `178f394d3f47b468` · [KnockbackControlEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/KnockbackControlEvent.java) · `8233bec961c286c2` · [EntityBulwarkGreatshieldPushMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EntityBulwarkGreatshieldPushMixin.java) · `51385f3ab8d8ae6f` · [MulticastEchoStaffAttackHandler](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/multicastechostaff/MulticastEchoStaffAttackHandler.java) · `599dbc89772fe429`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.utility.CombatTools`

**NÃO VERIFICADO em jogo.** Cruzar as três APIs com invocação, dono ausente, times, dragão, alvo não vivo, recuo, evento cancelado e dano absorvido. Reproduzir a dependência com `javap -p -c -classpath "$IRON" io.redspace.ironsspellbooks.api.util.Utils`.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
