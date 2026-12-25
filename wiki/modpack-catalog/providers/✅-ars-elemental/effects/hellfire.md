# MagicFireEffect — `ars_elemental:hellfire`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Muda a atribuição de dano de fogo e a interação com armadura.

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `MagicFireEffect` em MOB_EFFECT. `KindlingPerkMixin` e `GlyphEvents` referenciam MAGIC_FIRE. `DamageEvents.changeDamageType` @1–104, no Pre de magia, exige fonte IS_FIRE e alvo vivo com Fire Resistance e MAGIC_FIRE. Substitui a fonte por [hellfire](../damage/hellfire.md) com o causador e copia a sorte quando a origem é SpellDamageSource.

## Parâmetros e condições

`preReductionDamageTweaking` multiplica por 0,85 a entrada de Earth no portador. Em `postReductionDamageTweaking` @1–53, fonte `IS_MAGIC` contra portador faz `newDamage + 0,5 × reduçãoArmor`. O status pode ser recusado pela bolha. O foco maior de fogo o aceita como gatilho de Spell Damage.

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar resistência a fogo, armadura, status simultâneos e aceitação do novo dano.
