# Spellbound Arms Module

**Módulo de interoperabilidade condicional** · `apprenticecodex:spellbound_arms_module`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Relaciona o poder mágico geral e de escola à composição de dano e à resistência do alvo.

## Ativação e consumidores

A modlist não relaciona `irons_artifice`. Para esse cenário, `ItemRegistry.<clinit>` @204 associa o ID a `IronsArtificeCompat.createSpellboundArmsModule()`. A consulta `ModList.isLoaded` @0–3 da fábrica seleciona o caminho da dependência. Sem ela, os offsets 12–30 devolvem um `Item` comum de pilha unitária. A receita exige `neoforge:mod_loaded` e o registro de eventos no `FMLCommonSetupEvent` depende da mesma presença. Resultado para o conjunto declarado — identidade preservada, sem ação do módulo, alvo, custo ou efeito ativo.

**Ramo opcional compilado.** Com a dependência presente a fábrica usa `IronsArtificeCompat$Loaded`. `SpellboundArmsModuleModifier.apply(ShotComponentMap)` incrementa `MODULE_COUNT`, inicialmente zero. `SpellboundArmsModuleEvents.onCompose` LOWEST requer n > 0 módulos. `power` lê `SPELL_POWER` geral G ou 1 sem atributo e percorre `SchoolRegistry.REGISTRY` para o maior `getPowerFor` estritamente acima de 1, com desempate pelo menor ID lexicográfico. Sem escola vencedora usa valor 1 e escola nula. Guarda P = G × maior valor no perfil. Sem autor usa P = 1 e escola nula.

## Parâmetros e custos

`Values.damageMultiplier` retorna 1 para n ≤ 0. Caso contrário, `F = 1 + (P − 1) × (0,5 + 0,15(n − 1))`, com os dois coeficientes configuráveis em [0,`Double.MAX_VALUE`]. `onCompose` acrescenta `F − 1` como `MULTIPLY_TOTAL` de `ShotComponents.DAMAGE`. A cor da escola selecionada alimenta partículas. Não há piso de F nesse cálculo.

`IronsArtificeManaEvents.calculate` soma C de Commence Magi uma vez se presente. Quando há Spellbound Arms, acrescenta `aN + bM`, com a = 1 e b = 0,25, ambos em [0,`Double.MAX_VALUE`]. N é o máximo entre zero e o dano calculado sem o modificador específico de Spellbound Arms, removido por identidade numa cópia. M é o máximo entre zero e o dano do perfil completo menos N. Arredonda a soma por teto, limitada a 2 147 483 647. `ComposeShotEvent` e `GunAboutToShootEvent` LOWEST montam e reavaliam `apprenticecodex:irons_artifice_mana_cost`. O segundo pede cancelamento com saldo insuficiente para jogador sem materiais infinitos. O custo positivo é solicitado em `IronsArtificeManaCost.onShot` via `ON_SHOT.getOrCreate` compartilhado. `setMana` tem piso zero e `SyncManaPacket` vai ao jogador real do servidor. Cobrança não exige perda de vida do alvo.

No servidor, `LivingIncomingDamageEvent` LOW exige entidade direta `Bullet` com módulo e multiplica o valor por `DamageSources.getResist` da vítima e escola salva. Quando Lodestone está carregado, fonte com autor vivo e tag `IS_MAGIC` transfere a operação para `LivingDamageEvent.Pre` LOWEST. No Iron's 3.16.4, X = `SPELL_RESIST` da vítima vezes resistência da escola, ou só `SPELL_RESIST` se escola nula. O fator é `2 − softCapFormula(X)`. A função retorna X até 1,5 e `2 − 0,25/(X − 1)` acima. Verificar com `javap -p -c -classpath "$IRON" io.redspace.ironsspellbooks.damage.DamageSources io.redspace.ironsspellbooks.api.util.Utils` em `getResist` @0–33 e `softCapFormula` @0–25.

## Autoria e ciclo de vida

O perfil conserva o poder do autor na composição. A resistência é lida no impacto. O evento `EntityJoinLevelEvent` com Malum marca `PROJECTILE_SOUL_INFO` como dano de alma no servidor. O cliente usa `SpellboundArmsModuleConfigState`. O módulo não cria cast ou entidade autônoma. Alcance próprio, seleção de alvo, nível e duração são N/A.

## Contrato de integração

O evento de dano e o modificador são pontos distintos. Uma perk em P pode afetar tanto o valor solicitado quanto o gasto M. Evitar aplicar a mesma resistência nas duas fases e contar partículas como dano aceito. A hipótese depende da integração opcional. Não atribuir Mastery a IDs inativos. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[IronsArtificeCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/IronsArtificeCompat.java) · `e0b2cc1db1d0aefd` · [SpellboundArmsModuleModifier](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/modifier/spellboundarmsmodule/SpellboundArmsModuleModifier.java) · `76e64d994c14b25e` · [SpellboundArmsModuleEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/SpellboundArmsModuleEvents.java) · `dd203c3c5f0c840b` · [SpellboundArmsModuleServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/SpellboundArmsModuleServerConfig.java) · `ff9a51d1ff5b35dd` · [IronsArtificeManaEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/IronsArtificeManaEvents.java) · `99eed6ebb30347a7` · [IronsArtificeManaCost](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/IronsArtificeManaCost.java) · `2ca61c64d3172041` · [SpellboundArmsLodestoneEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/SpellboundArmsLodestoneEvents.java) · `f0244dea776e8146` · [SpellboundArmsMalumEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/SpellboundArmsMalumEvents.java) · `e0913ce287a8f617`

- `data/apprenticecodex/recipe/spellbound_arms_module.json` · SHA-256 `4a6d343116f8e1e92ca22fb72dd68064bc679fc6ffb53573b898fbe23b7e7127`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.compat.ironsartifice.IronsArtificeCompat`

**NÃO VERIFICADO em jogo.** Verificar empates de escolas, potência menor que 1, cancelamento, perfil misto e compatibilidades opcionais isoladas. Os parâmetros descrevem chamadas do Codex. A execução no host opcional e a configuração efetiva ficam fora desta prova.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
