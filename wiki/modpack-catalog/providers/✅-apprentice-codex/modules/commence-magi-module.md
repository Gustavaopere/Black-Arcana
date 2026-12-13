# Commence Magi Module

**Módulo de interoperabilidade condicional** · `apprenticecodex:commence_magi_module`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Propõe um multiplicador ao dano de um impacto qualificado no perfil mágico opcional.

## Ativação e consumidores

A modlist não relaciona `irons_artifice`. Para esse cenário, `ItemRegistry.<clinit>` @238 associa o ID a `IronsArtificeCompat.createCommenceMagiModule()`. A consulta `ModList.isLoaded` @0–3 da fábrica seleciona o caminho da dependência. Sem ela, os offsets 12–30 devolvem um `Item` comum de pilha unitária. A receita exige `neoforge:mod_loaded` e o registro de eventos no `FMLCommonSetupEvent` depende da mesma presença. Resultado para o conjunto declarado — identidade preservada, sem ação do módulo, alvo, custo ou efeito ativo.

**Ramo opcional compilado.** Com a dependência presente a fábrica usa `IronsArtificeCompat$Loaded`. `CommenceMagiModuleModifier.apply(ShotComponentMap)` incrementa `MODULE_COUNT`, inicialmente zero. `ComposeShotEvent` LOWEST grava multiplicador e custo com n > 0 módulos. `BulletImpactEvent` LOWEST inclusive cancelado apaga o impacto anterior no servidor. Com evento válido, módulos presentes e `EntityHitResult` sobre `LivingEntity`, registra alvo, posição, resultado de `CombatTools.isHeadShot` e marca de consumo inicialmente falsa.

## Parâmetros e custos

`isHeadShot` compara a posição Y do impacto com o intervalo aberto em torno de `getEyeY()` de semilargura `max(altura da AABB/3, 0,5)/2`. `LivingIncomingDamageEvent` LOWEST exige o tipo `BULLET_DAMAGE_TYPE`, entidade direta `Bullet` e alvo idêntico no impacto ainda não consumido. Consome a marca antes de testar o resultado. Se qualificado, solicita `min(Float.MAX_VALUE, dano do evento × F)`. `Values.headshotMultiplier` usa F = 1 para n ≤ 0 e `1 + (100 + 25(n − 1))/100` por padrão para n positivo. Os percentuais inicial e adicional e C = 30 de mana admitem inteiros de 0 a 2 147 483 647. O perfil de dano geral não é reescrito pelo tratamento de impacto.

`IronsArtificeManaEvents.calculate` soma C de Commence Magi uma vez se presente. Quando há Spellbound Arms, acrescenta `aN + bM`, com a = 1 e b = 0,25, ambos em [0,`Double.MAX_VALUE`]. N é o máximo entre zero e o dano calculado sem o modificador específico de Spellbound Arms, removido por identidade numa cópia. M é o máximo entre zero e o dano do perfil completo menos N. Arredonda a soma por teto, limitada a 2 147 483 647. `ComposeShotEvent` e `GunAboutToShootEvent` LOWEST montam e reavaliam `apprenticecodex:irons_artifice_mana_cost`. O segundo pede cancelamento com saldo insuficiente para jogador sem materiais infinitos. O custo positivo é solicitado em `IronsArtificeManaCost.onShot` via `ON_SHOT.getOrCreate` compartilhado. `setMana` tem piso zero e `SyncManaPacket` vai ao jogador real do servidor. Cobrança não exige perda de vida do alvo.

## Autoria e ciclo de vida

A autoria vem da entidade direta e do dono definidos pelo provider externo. `CommenceMagiModuleHeadshotSound.onHit` retira a marca e pede som no mesmo alvo qualificado independentemente do dano líquido. O componente de impacto é do perfil em execução. O cliente consulta `CommenceMagiModuleConfigState`. Duração própria, recarga de cast, geometria de trajetória e seleção de outro alvo são N/A para este modificador.

## Contrato de integração

Os eventos são pontos condicionais existentes. Uma perk de multiplicador afetaria o valor antes da aceitação de dano. Separar solicitação, marca consumida e som para evitar duplicação. A hipótese depende da integração opcional. Não atribuir Mastery a IDs inativos. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[IronsArtificeCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/IronsArtificeCompat.java) · `e0b2cc1db1d0aefd` · [CommenceMagiModuleModifier](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/modifier/commencemagimodule/CommenceMagiModuleModifier.java) · `0bde7bf31046e1ff` · [CommenceMagiModuleEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/CommenceMagiModuleEvents.java) · `d18b43d287e6beed` · [CommenceMagiModuleServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/CommenceMagiModuleServerConfig.java) · `347a443505d79498` · [CombatTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/CombatTools.java) · `f292b25c085ba664` · [CommenceMagiModuleHeadshotSound](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/modifier/commencemagimodule/CommenceMagiModuleHeadshotSound.java) · `5bb2aa5ddd862317` · [IronsArtificeManaEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/IronsArtificeManaEvents.java) · `99eed6ebb30347a7` · [IronsArtificeManaCost](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/IronsArtificeManaCost.java) · `2ca61c64d3172041`

- `data/apprenticecodex/recipe/commence_magi_module.json` · SHA-256 `ff8fef360af3194c4044fcbaaef638550361022de9d28b9a72cfc7c9f2c2fd8c`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.compat.ironsartifice.IronsArtificeCompat`

**NÃO VERIFICADO em jogo.** Comparar o item sem dependência com perfis de teste no host compatível, duas cópias, limite vertical exato e cancelamento de dano. Os parâmetros descrevem chamadas do Codex. A execução no host opcional e a configuração efetiva ficam fora desta prova.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
