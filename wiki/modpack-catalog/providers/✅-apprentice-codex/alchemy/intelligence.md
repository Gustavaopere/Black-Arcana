# Intelligence · potência mágica

**Família de poções** · `apprenticecodex:intelligence` · `apprenticecodex:long_intelligence` · `apprenticecodex:strong_intelligence`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Aumenta a potência geral de feitiços e serve de base às [afinidades](school-affinity.md).

## Ativação e consumidores

`PotionRegistry.register` conecta o registro de poções e `addRecipes(RegisterBrewingRecipesEvent)`. Combinar Strength com `apprenticecodex:arcane_cinder`. As três entradas de Strength já nas variantes normal, longa e forte mantêm a variante de saída. `EffectRegistry` associa `apprenticecodex:intelligence` a `Intelligence`.

## Parâmetros e custos

As versões base, longa e forte duram 3.600, 9.600 e 1.800 ticks, com amplificadores 0, 0 e 1. Redstone estende a base, pó de pedra luminosa cria a forte. Os mixes são registrados por tipo de poção. O suporte de preparo responde pelos ingredientes e combustível. Mana e cooldown de cast são N/A. O construtor registra modificador `apprenticecodex:intelligence_spell_power` em `AttributeRegistry.SPELL_POWER` do Iron’s, operação `ADD_MULTIPLIED_TOTAL` e valor `0,10 × (a + 1)` para amplificador a. Equivale a +10% no I e +20% no II, antes dos demais modificadores e limites do atributo. Sem dano ou área próprios.

## Autoria e ciclo de vida

O alvo é o portador vivo da instância aceita pelo host. Amplificador e duração efetivos residem no efeito da entidade. O frasco transporta o conteúdo da poção. O host controla aplicação, substituição, duração e expiração no servidor, inclusive diferenças para efeitos arremessáveis ou de nuvem. A origem da mistura não concede autoria de dano ao fabricante.

## Contrato de integração

A API de preparo é real. O modificador é observável em `Intelligence`. Uma perk sobre SPELL_POWER precisaria distinguir a fonte e a instância ativa para evitar somar o mesmo efeito na ingestão e na atualização do atributo. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[Intelligence](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/effect/Intelligence.java) · `8f95338550f22ee5` · [PotionRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/PotionRegistry.java) · `890f75146a957765` · [EffectRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/EffectRegistry.java) · `6631a5f29a6895ac`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.effect.Intelligence`

**NÃO VERIFICADO em jogo.** Medir o atributo antes, durante e após a substituição por variante mais forte, remoção e reconexão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
