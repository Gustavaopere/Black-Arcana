# Comfort Sandwich · regeneração prolongada

**Alimento** · `apprenticecodex:comfort_sandwich`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** O alimento concede a mesma família de efeito de [Meditation](meditation.md) em uma janela própria.

## Ativação e consumidores

`ItemRegistry` registra alimento sempre comestível. Ao concluir o uso, o host solicita `apprenticecodex:mana_regeneration` com probabilidade 1 no consumidor. A receita de alimentação não exige seleção de inimigo. Reduções por outros mods e recusa do efeito dependem do host.

## Parâmetros e custos

Nutrição 7, saturação configurada 1,6, duração 1.200 ticks, amplificador 0 (+25%). `ManaRegeneration` modifica `MANA_REGEN` por `ADD_MULTIPLIED_TOTAL` com 0,25 × (max(0,a)+1). Consumo de alimento pela regra do host, normalmente uma unidade em sobrevivência. Dano, cooldown de magia e mana de ativação N/A.

## Autoria e ciclo de vida

Efeito temporário no consumidor, sujeito à substituição de amplificador e remoção no servidor. A pilha não guarda uma reserva de mana.

## Contrato de integração

O construtor registra as propriedades e o consumidor real é o atributo. Uma perk de duração precisaria correlacionar ingestão concluída e efeito aplicado apenas uma vez. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) · `c1ffe791d657174b` · [ManaRegeneration](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/effect/ManaRegeneration.java) · `88419d5b8d12ff94`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.registry.ItemRegistry`

**NÃO VERIFICADO em jogo.** Ensaiar jogador saciado, efeito forte já presente e reconexão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
