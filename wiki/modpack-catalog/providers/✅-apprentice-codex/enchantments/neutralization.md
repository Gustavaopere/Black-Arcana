# Neutralization

**Encantamento** · `apprenticecodex:neutralization` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.neutralization` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Permite pagar mana para impedir uma flecha antimágica ou um contrafeitiço.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/neutralization.json` usa `#apprenticecodex:mana_shield_charm_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/mana_shield_charm_enchantable.json` abrange 1 ID(s) de `apprenticecodex` após resolver referências locais.

- `mana_shield_charm`

Nível normal `L = 1…1`, peso 2, custo de bigorna declarado 1. A janela de seleção vai de `20` a `50`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Exclusão por `#apprenticecodex:exclusive_set/mana_shield_charm` com `apprenticecodex:shell` e `apprenticecodex:synchronization`.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.NEUTRALIZATION` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

`item.curios.manashieldcharm.ManaShieldCharm` tem encantabilidade 15. O efeito exige o primeiro `mana_shield_charm` equipado segundo Curios (#211), lido em cópia. Nível positivo habilita o modo uma vez. `ManaShieldCharmEvents` processa `LivingIncomingDamageEvent` de ServerPlayer. Em HIGHEST e HIGH, `ManaDefenseImmunityResolver` testa em ordem a janela do escudo, Mirage Avoidance, Mantle Blink, Quick Blink e Mantle Elemental Dash. Se nenhuma imunidade cancelar, HIGH aplica a redução de queda de Mana Maneuver Gear e então chama `ManaShieldCharmLogic.onLivingAttack`.

Exige evento ativo, dano D positivo, jogador vivo sem invulnerabilidade de habilidade, MagicData, estado disponível, sem bloqueio por esgotamento e sem INERT_MANA_SHIELD. Se T > 0 e `invulnerableTime > floor(T / 2)`, cancela sem custo salvo fonte BYPASSES_COOLDOWN. A flecha antimágica é tratada antes de escolher o modo. Sem neutralização paga, tenta aplicar INERT_MANA_SHIELD por 600 ticks, toca o som de quebra e segue resolvendo este golpe. Em coexistência forçada, Shell precede Synchronization. Neutralization é testado separadamente.

## Cálculo, consumidores e resultado

Se a entidade direta for `AntiManaArrowEntity`, exige o custo inteiro `neutralizationAntiManaArrowManaCost = 50`. Com saldo suficiente debita esse valor, cancela (182), aplica a janela T e exibe a barreira. Sem saldo suficiente entra no ramo de inércia descrito acima. Na ausência dos outros modos, o golpe usa o custo base.

`ManaShieldCharmEvents.onCounterSpell(CounterSpellEvent)` em HIGHEST exige alvo ServerPlayer vivo, evento ativo, equipamento, estado recuperado, ausência de inércia e MagicData. `ManaShieldCharmLogic.onCounterSpell` (94–122) exige saldo integral de `neutralizationCounterspellManaCost = 100`. Debita e cancela sem conceder janela T. Saldo insuficiente deixa o evento seguir sem débito especial. Ambos os custos aceitam zero.

Configuração SERVER em `Items.ManaShieldCharm` via `ManaShieldCharmServerConfig.define`. Valores de mana entre 0 e 10.000. Base `manaPerDamage = 25`, limiar inteiro `recoveryThresholdMana = 100` e T = `invulnerableTimeTicks = 20` (0…72.000 ticks).

`negateDamageWithMana` (29–130) processa parcelas de até 1 ponto. Fração paga uma unidade de custo inteira. Se sobrar mana positiva insuficiente, a última parcela ainda é absorvida e zera o saldo. Custo zero absorve tudo sem gasto. A resolução normal grava uma queda de mana acima de 0,0001. Sem dano negado, mantém o evento. Se houver sobra de dano, `setAmount` (477) encaminha o residual. Bloqueio total cancela (394 ou 429), eleva a janela de invulnerabilidade ao menos a T e distingue na animação se a mana acabou. O dano final ainda depende do restante da cadeia defensiva.

## Estado e autoria

O alvo é o próprio portador. Preserva a fonte do dano e não cria agressor, área ou projétil. `applyManaResult` grava o saldo não negativo em `MagicData.setMana` (24). Se o gasto superar 0,0001 e zerar a mana, limiar positivo ativa `MANA_SHIELD_CHARM_STATE.cooldownActive`. O primeiro Curio no tick e as verificações de evento liberam ao recuperar o limiar ou configurá-lo em zero. `ManaShieldCharmState.save/load` guarda o booleano no estado do jogador. `CapabilityEvents.onPlayerClone` copia os dados e reseta este estado em morte, também tratado por `onDeath`. `ManaShieldCharmConfigState` alimenta a dica do cliente. A decisão do evento é do servidor.

## Interoperabilidade e Mastery

Os eventos já existem. O cálculo interno permite observar os dois custos independentes. Uma perk nesse ponto deve preservar a ordem de imunidades. Mastery vinculada a uma defesa confirmada por evento evita contar novamente prioridade, animação e atualização do Curio. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [ManaShieldCharm](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manashieldcharm/ManaShieldCharm.java) · [ManaShieldCharmEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manashieldcharm/ManaShieldCharmEvents.java) · [ManaShieldCharmLogic](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manashieldcharm/ManaShieldCharmLogic.java) · [ManaDefenseImmunityResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manashieldcharm/ManaDefenseImmunityResolver.java) · [ManaShieldCharmServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ManaShieldCharmServerConfig.java) · [ManaShieldCharmState](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/capability/codexspelldata/spellstates/ManaShieldCharmState.java) · [EquipmentGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/manashield/EquipmentGameTests.java) · [ManaShieldShellResidualGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/manashield/ManaShieldShellResidualGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.curios.manashieldcharm.ManaShieldCharmLogic` · SHA-256 da classe `5d17b7ecf89362b47e489d833eb5e96f39d03f562962ac53b8043daca7463d8f`. SHA-256 do JSON `26bf6bb040e44a1112b23f8735945385e24c96f721b3b99ccd99b4a8e5c49411`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, comparar custos exatos, saldo um ponto abaixo e valor configurado zero e verificar o bloqueio após morte e reconexão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
