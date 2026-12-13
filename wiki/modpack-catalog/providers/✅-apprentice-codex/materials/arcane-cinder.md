# Arcane Cinder · combustível e alquimia

**Item e modificação de processamento** · `apprenticecodex:arcane_cinder`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Acelera o processamento enquanto o forno consome este combustível e participa do preparo de [Intelligence](../alchemy/intelligence.md).

## Ativação e consumidores

`ArcaneCinderItem.getBurnTime(ItemStack,RecipeType)` oferece 2.400 ticks. No `serverTick` de `AbstractFurnaceBlockEntity`, o mixin observa o combustível no slot 1 ao renovar litTime. Uma troca de pilha posterior não muda por si só a marca. `shouldSpeedUp` exige combustível ativo e forno permitido.

## Parâmetros e custos

`limitArcaneCinderSpeedupToVanillaFurnaces=true` aceita instâncias de FurnaceBlockEntity, BlastFurnaceBlockEntity ou SmokerBlockEntity. Desligado, admite outras subclasses do hospedeiro. A injeção desconta um tick adicional se ainda há tempo e limpa a flag ao esgotar. No avanço elegível soma mais 1 ao progresso até o teto da receita antes da conclusão. A taxa pode atingir dois passos por tick, com custo acelerado de combustível. Sem gasto próprio de mana. Alvo por bloco, dano, área e cooldown são N/A.

## Autoria e ciclo de vida

`apprenticecodex:arcane_cinder_fuel_active` é persistido no NBT da entidade do bloco com o estado de cozimento. O forno do servidor consome e produz. Hoppers podem alimentar sem jogador identificado.

## Contrato de integração

A duração é exposta pelo item. A aceleração vem de injeções específicas. Uma perk de eficiência teria de reconciliar tempo e resultado, sem creditar cada tick como produção. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ArcaneCinderItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/ArcaneCinderItem.java) · `f84ccc995f722e57` · [AbstractFurnaceBlockEntityMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/AbstractFurnaceBlockEntityMixin.java) · `1084b19f266448db` · [ArcaneCinderServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ArcaneCinderServerConfig.java) · `18b678b9332b340d`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.ArcaneCinderItem`

**NÃO VERIFICADO em jogo.** Trocar combustível por funil, salvar antes do último tick e comparar forno comum, defumador e forno de terceiros.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
