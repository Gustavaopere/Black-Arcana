# School Affinity · afinidade por escola

**Família dinâmica, nome técnico coletivo** · `apprenticecodex:school_affinity`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Uma mesma mecânica reserva 25 slots de escola. Cada slot NN de `00` a `24` registra o efeito `affinity_NN` e três poções `affinity_NN`, `long_affinity_NN` e `strong_affinity_NN` no namespace `apprenticecodex`. A chave coletiva no cabeçalho é de apresentação, sem um 26º efeito.

## Ativação e consumidores

`PotionRegistry.register` conecta o registro de poções e `addRecipes(RegisterBrewingRecipesEvent)`. `EffectRegistry` e `PotionRegistry` usam `SchoolAffinityRegistry.getDefinitions()` nos eventos de registro. `ensureBindingsResolved` mantém Fire, Ice, Lightning, Holy, Ender, Blood, Evocation, Nature e Eldritch em 00–08. Escola ausente ou sem atributo resolvível deixa o slot sem uso. As extras precisam de atributo de potência, são ordenadas pela chave de tradução ou pelo ID como alternativa e ocupam no máximo 16 slots. `resolveSelectedExtraSchools` aplica prioridades, ignora IDs ausentes e preserva exclusões sobre prioridades. As internas são fixas. Entradas em `school_affinity_policies` têm precedência sobre a configuração comum.

`resolveBrewingCatalysts` prefere override válido em `school_affinity_catalysts` e recorre aos focos. Redstone e glowstone dust viram os respectivos blocos para evitar choque com extensão e amplificação. Em conflito, um único candidato interno vence. Sem vencedor único, o catalisador conflitante fica indisponível. `SchoolAffinityPotionBrewing.getTransitions` troca [Intelligence](intelligence.md) de cada variante pela afinidade correspondente usando o catalisador.

## Parâmetros e custos

As versões base, longa e forte duram 3.600, 9.600 e 1.800 ticks, com amplificadores 0, 0 e 1. Redstone estende a base, pó de pedra luminosa cria a forte. Os mixes são registrados por tipo de poção. O suporte de preparo responde pelos ingredientes e combustível. Mana e cooldown de cast são N/A. `SchoolAffinityEffect.addAttributeModifiers(AttributeMap,int)` resolve a escola e o atributo com `MagicTools.resolveSchoolPowerAttribute`. Sem instância não aplica. Remove o ID `apprenticecodex:school_affinity_slot_<índice>` antes de adicionar modificador permanente `ADD_MULTIPLIED_TOTAL` de 0,10 × (amplificador + 1). A remoção consulta a escola novamente e retira esse ID. Sem dano periódico ou alcance próprios.

## Autoria e ciclo de vida

O alvo é o portador vivo da instância aceita pelo host. Amplificador e duração efetivos residem no efeito da entidade. O frasco transporta o conteúdo da poção. O host controla aplicação, substituição, duração e expiração no servidor, inclusive diferenças para efeitos arremessáveis ou de nuvem. A origem da mistura não concede autoria de dano ao fabricante. A associação não é o nome gravado no frasco. `SchoolAffinityTagCacheEvent` e `SchoolAffinityAssignmentSyncEvents` tratam invalidação e sincronização de IDs e catalisadores. Se houver atribuições sincronizadas elas têm precedência. Uma troca de escola pode mudar qual atributo a remoção encontra.

## Contrato de integração

Os dados e atributos são extensões reais. Uma perk hipotética deve resolver o ID de escola no servidor e conferir o atributo efetivo após reload, sem inferir Mastery pelo sufixo numérico. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SchoolAffinityRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SchoolAffinityRegistry.java) · `fb657d88d37b6b59` · [SchoolAffinityEffect](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/effect/SchoolAffinityEffect.java) · `13354580761c3116` · [SchoolAffinityPotionVariant](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/potion/SchoolAffinityPotionVariant.java) · `95adb60d864e304a` · [SchoolAffinityPotionBrewing](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SchoolAffinityPotionBrewing.java) · `4b537bc21a81c314` · [SchoolAffinityAssignmentSyncEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/SchoolAffinityAssignmentSyncEvents.java) · `5150db46545838a1` · [SchoolAffinityTagCacheEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/SchoolAffinityTagCacheEvent.java) · `d732e3e21d2086c4`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.utility.SchoolAffinityRegistry`

**NÃO VERIFICADO em jogo.** Testar duas escolas com o mesmo foco, slot não associado, 17 extras e desconexão com efeito em curso.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
