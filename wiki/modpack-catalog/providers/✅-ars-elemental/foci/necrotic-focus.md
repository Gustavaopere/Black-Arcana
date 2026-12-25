# Necrotic Focus — `ars_elemental:necrotic_focus`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Foco de Necromancy em `curios:an_focus`, com conversão de cast por aliados mortos-vivos.

## Gatilho e fluxo nativo

`NecroticFocus.applyItemModifiers` @1–53 soma +1 ao modificador de dano antes do filtro. Em Necromancy pede +2 em duração e, para Heal, Phantom ou Summon Undead, mais +2 em amplificação. `Events.focusDiscount` usa o desconto maior padrão 25%, [como nos demais focos](../HOST-CONSUMERS.md).

## Parâmetros e condições

`castSpell(SpellCastEvent)` @1–211, servidor, Player com foco equipado e método Homing Projectile, busca Mob na AABB do bloco inflada em 30, filtrando `IUndeadSummon` pelo UUID do dono. Para cada um, orienta o olhar pelo alvo, último mob ferido ou vetor de visão e solicita `EntitySpellResolver.onCast` com cópia do contexto, caster da entidade e pilha vazia. Não há limite numérico explícito do laço. `lifeSteal(LivingDeathEvent)` @1–107 solicita cura 2 ao dono encontrado de `IUndeadSummon` causador no servidor e cria efeito de seguimento. Esse método não exige presença do foco.

`data/ars_elemental/recipe/necrotic_focus.json` · `ars_nouveau:enchanting_apparatus`. Centro `ars_nouveau:summon_focus`, pedestais 2 × `minecraft:wither_rose` + `minecraft:wither_skeleton_skull` + `#sauce:anima_essence`. Source de fabricação `0`. `keepNbtOfReagent=false`.

## Estado e interoperabilidade

Separar a atribuição do dono da entidade que dispara. Alcance e custo efetivo dependem do resolver. N/A cooldown local. O evento de morte pode ser alterado por outro listener. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar dois donos, morte vetada, magia redirecionada e custos por entidade.
