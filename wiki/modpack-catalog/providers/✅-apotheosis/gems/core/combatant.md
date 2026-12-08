# Combatant — gema

**✅ Contrato técnico estático — fonte da release 8.9.0, sem paridade binária comportamental comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

JAR anteriormente identificado: `Apotheosis-1.21.1-8.9.0.jar`, SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. [JSON da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/gems/core/combatant.json), blob `81d2b30b9e21a864ddfd13f631024d52ccdb86d3`, igual ao histórico. AA 2.11.0, Placebo 9.9.4. A modlist publicada ainda indica 8.8.0; identidade física prévia, sem nova inspeção. [Evidências e delta por classe](../../GEMS-CORE-8.9.0.md).

Arrow damage, redução de dano físico e desgaste: AA mantém consumidor de projétil e predicado físico, Apotheosis mantém dispatcher de dano e mixin de desgaste. O novo tick de antigravidade não é bônus desta gema.

Os parâmetros e as cadeias históricas abaixo foram confrontados com as alterações das releases fixadas e permanecem aplicáveis no recorte delimitado, com as ressalvas acima e no dossiê. As URLs e hashes da seção histórica não identificam o JAR atual. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`.


## Identidade e proveniência

Registry dinâmico gems; ID `apotheosis:core/combatant`; item e codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/combatant.json), Git blob SHA-1 `81d2b30b9e21a864ddfd13f631024d52ccdb86d3`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303 (modlist #30 22/09/2026); Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. JAR não relido; paridade binária não comprovada. [Dossiê](../../CORE-GEMS-8.8.0.md).

Peso 100, qualidade .1, constraints default vazio, min_purity cracked, unique true (rejeita inserção repetida desta gema no mesmo item se já houver instância válida). Não é restrição global por jogador. Categoria no namespace apotheosis; multi aplica ambas as linhas, não cria duas gemas.

## Ativação, custos e estado

Inserção SocketingRecipe/SocketHelper com slot vazio/inválido, categoria/pureza compatíveis e eventos de validação. Consumo nativo da gema na receita; helper cria cópia, não debita entrada diretamente. Componentes gem/purity/sockets/socketed_gems persistentes. Um bônus por categoria; pureza discreta, não StepFunction/nível de afixo. Gema solta não despacha bônus. [Cadeia causal](../../CORE-GEMS-8.8.0.md).

## Parâmetros stock

| Categoria | Recurso | Operação/unidade | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---:|---:|---:|---:|---:|---:|
| bow,trident | apothic_attributes:arrow_damage | ADD_MULTIPLIED_BASE | 0.05 | 0.15 | 0.2 | 0.3 | 0.4 | 0.55 |
| chestplate,leggings | physical | fração | 0.05 | 0.075 | 0.125 | 0.175 | 0.225 | 0.275 |
| melee_weapon | durability | fração | 0.05 | 0.1 | 0.15 | 0.225 | 0.3 | 0.4 |

D/A/CD = ticks/amplificador zero-based/ticks; — = inelegível, não zero. Valores de atributos são modificadores, não totais finais.

## Consumidores e condições

- **bow,trident / apothic_attributes:arrow_damage:** AA join no servidor, AbstractArrow, owner LivingEntity, marcador apothic_attributes.arrow.done: baseDamage*=atributo efetivo. Flecha usa velocidade no impacto; tridente tem fórmula própria. [Consumidor](../../affixes/ranged/attribute/elven.md).
- **chestplate,leggings / physical:** [DamageReductionBonus.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/DamageReductionBonus.java) onHurt(GemInstance,DamageSource,LivingEntity,float):float aplica D*(1-r) se !BYPASSES_INVULNERABILITY, !BYPASSES_ENCHANTMENTS, physical (#neoforge:is_physical e não #apothic_attributes:is_non_physical). AdventureEvents.onDamage LOW percorre getAllSlots do receptor; attachment antes, gems antes de affixes por stack; sem filtro de slot explícito. Redutores puros multiplicam fatores, antes de escudo/armadura/efeitos/absorção. [Predicados](../../ARMOR-DAMAGE-REDUCTION-AFFIXES-8.8.0.md).
- **melee_weapon / durability:** [DurabilityBonus.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/DurabilityBonus.java) getDurabilityBonusPercentage lê r por pureza. [EnchantmentHelperMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mixin/EnchantmentHelperMixin.java) no RETURN de processDurabilityChange(ServerLevel,ItemStack,int):int, retorna se N<=0; combina componente, gemas e afixos por [ApothMiscUtil.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/util/ApothMiscUtil.java) duraProd(a,b)=a+(1-a)*b. Para frações positivas, r_total=1-prod(1-r_i); cada unidade de desgaste N recebe sorteio nextFloat<=chance, bloqueia 1 unidade, delta invertido se chance negativa. Retorno N-bloqueadas; não muda durabilidade máxima.

Atributos passivos no portador conforme grupo de slots. Dano, cura, alcance, estado, owner e CD descritos onde aplicáveis. Sem AOE, summons, mana ou cast próprios. Custos de uso, mitigação e movimento são nativos; não duplicar pipeline.

## Validação

Reproduzir pela revisão, blob e mapa de pureza/categorias; seguir consumidores e dispatch. Configuração efetiva, extras de datapack, JAR e QA não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
