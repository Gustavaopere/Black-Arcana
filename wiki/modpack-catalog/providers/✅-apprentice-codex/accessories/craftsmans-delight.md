# Craftsman's Delight

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Altera custos, recargas e resultados de trabalho das magias compatíveis.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `CRAFTSMANS_DELIGHT` → `apprenticecodex:craftsmans_delight`. Encaixe declarado em `data/curios/tags/item/ring.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Consulta o anel equipado no momento do uso. O teste é booleano mesmo com várias cópias. `ICraftsmansDelightAffectedSpell` habilita mana e recarga de Earth Forge, Graced Rain, Grind Runner, Harvest Moon, Heavenly Fist, Linear Build, Mana Mending, Thermal Process, Tiny Lumberjack e World Flatter. Acrescenta `irons_spellbooks:touch_dig` e `irons_spellbooks:spectral_hammer`. Lista de tooltip e habilitação efetiva são verificadas separadamente.

## Efeitos e parâmetros

- Em `SpellOnCastEvent` do jogador no servidor, custo positivo vira `max(1, round(custo × 0,5))`. A prévia também aparece em `SpellManaCostDiscounts`. O lançamento ainda depende das verificações de Iron's.
- Em `SpellCooldownAddedEvent.Pre` HIGH, recalcula ticks com a fonte resolvida por `MithrilFreecastStaffCastContext` ou a do evento. Para base positiva B, compara B, `max(1, trunc(B × cooldownMultiplier))` e o candidato de botas Magi Agent, escolhendo o menor positivo. Base zero continua zero. `cooldownMultiplier` padrão 0,5 [0, 1]. Resultado truncado após multiplicar por `2 − softCapFormula(COOLDOWN_REDUCTION)` e, em SWORD, por `SWORDS_CD_MULTIPLIER`. Em Iron's `Utils.softCapFormula(double)` @0–25 devolve x até 1,5 e `2 − 0,25/(x − 1)` acima.
- World Flatter e Tiny Lumberjack dobram a velocidade de quebra e copiam encantamentos não vazios da mão para a ferramenta virtual. O primeiro troca ferro por netherita. O segundo move apenas novos itens na caixa do bloco inflada em 1,5 para a posição de atração, zerando velocidade e espera de coleta. Processamento ×1,5 em Grind Runner, Thermal Process, Mana Mending e Heavenly Fist (piso neste último). Heavenly Fist usa picareta de diamante com a transferência para cristais. Linear Build passa de 24 a 32 blocos e consulta o desconto por bloco. Harvest Moon inclui ovelhas elegíveis na seleção da própria magia.
- Graced Rain, Grind Runner, Harvest Moon, Mana Mending, Thermal Process, Tiny Lumberjack e World Flatter pedem `craftsmans_delight_mobility` por 5 ticks, amplificador 0. `DynamicCastingMobilityEffect` divide o espaço de `CASTING_MOVESPEED` até 0,8, descontando o bônus externo não negativo, proporcionalmente aos alvos ativos. Em Graced Rain, no ramo de cura de `AgeableMob`, desloca a idade em ticks para zero sem cruzá-lo por `max(1, ceil(abs(idade) × 0,10))`. `gracedRainGrowthDenylist` (negativa) e `gracedRainBreedingCooldownDenylist` (positiva) são listas de IDs inicialmente vazias.
- Os mixins de Touch Dig elevam a busca de 8 a 16 blocos. A integração condicional com Malum #389 pode acionar `triggerSpellweavingEffect` após troca efetiva do bloco por jogador com Spellweaving Pickaxe e teste inicial de correspondência negativo. Spectral Hammer usa cópia da mão para drops. Aplicação dos mixins no conjunto instalado requer QA.

## Autoria, estado e rede

O conjurador e o dono da entidade mágica continuam responsáveis. `EquipmentSpellTimingConfigState` guarda a previsão sincronizada do multiplicador. O anel não salva saldos nem cria um alvo geométrico próprio. Limites de operação, permissões de quebra e aceitação de efeitos pertencem aos consumidores individuais.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [CraftsmansDelight](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/craftsmansdelight/CraftsmansDelight.java) — `applyManaCostDiscount(int, LivingEntity)` @0–25, `applyCooldownDiscount(int, LivingEntity)` @0–38, `applyCastingMobility(LivingEntity)` @0–42.
- [CraftsmansDelightSpellSupport](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/craftsmansdelight/CraftsmansDelightSpellSupport.java) — `isManaCostDiscountTarget(String)` @0–45, `isCooldownReductionTarget(AbstractSpell)` @0–33.
- [CraftsmansDelightCooldownReductionEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/craftsmansdelight/CraftsmansDelightCooldownReductionEvent.java) — `onSpellCooldownAdded(SpellCooldownAddedEvent$Pre)` @0–110.
- [WeaponImbueCooldownHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/WeaponImbueCooldownHelper.java) — `getEffectiveSpellCooldown(AbstractSpell, Player, CastSource)` @0–43.
- [CraftsmansDelightServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/CraftsmansDelightServerConfig.java) — `define(ModConfigSpec$Builder)` @0–79.
- [TouchDigSpellMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/TouchDigSpellMixin.java).
- [SpectralHammerMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/SpectralHammerMixin.java).
- [MalumTouchDigSpellweavingMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/MalumTouchDigSpellweavingMixin.java).

## Interoperabilidade e validação

Os dois eventos Iron's são públicos. Uma perk de velocidade seria hipótese nos cálculos de quebra ou processamento, sem acumular sobre a previsão. Mastery correlaciona jogador, magia e operação aceita, evitando repetir por reconsulta de ferramenta ou efeito. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, medir custos ímpares, botas simultâneas, troca de mão durante a quebra e crescimento com lista de exclusão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
