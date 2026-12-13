# Glow Energy

**Encantamento** · `apprenticecodex:glow_energy` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.glow_energy` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Aumenta o amplificador dos efeitos e encurta os efeitos temporários.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/glow_energy.json` usa `#apprenticecodex:flask_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/flask_enchantable.json` abrange 2 ID(s) de `apprenticecodex` após resolver referências locais.

- `spellcasters_flask`, `alchemists_flask`

Nível normal `L = 1…3`, peso 1, custo de bigorna declarado 2. A janela de seleção vai de `20 + 9 × (L − 1)` a `70 + 9 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Exclusão por `#apprenticecodex:exclusive_set/red_glow_energy` com `apprenticecodex:red_energy`.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.GLOW_ENERGY` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

Em `item.flask.AbstractPotionFlaskItem`, a encantabilidade é 10. `supportsEnchantment` aceita o resultado herdado ou o conjunto próprio, e `isBookEnchantable` exige permissão da superclasse e suporte a todas as chaves do livro. `SpellcastersFlask` acrescenta Guzzle às três opções comuns. A capacidade disponível e os efeitos são consultados na pilha usada.

Em `SpellcastersFlask.use` ou `onItemUseFirst`, beber exige dose disponível e efeitos extraíveis. A interação com caldeirão tem precedência e Alchemy Brewer recebe PASS após o tratamento comum. `finishUsingItem(ItemStack, Level, LivingEntity)` revalida os efeitos. Sem efeitos retorna a pilha. Com efeitos, no servidor, tenta aplicar cada um ao próprio consumidor e então diminui as doses mesmo se um efeito for recusado. Efeito instantâneo chama `applyInstantenousEffect` com intensidade 1, os demais passam por `addEffect`. O fluxo também aciona o critério de consumo para ServerPlayer, estatística de uso para Player e evento DRINK.

Na outra rota, `spell.extract.Extract.onCast` em ServerLevel resolve `AlchemistsFlask` nas mãos, revalida a seleção e chama `createExtractedPotionForThrow`. Só conteúdo aceito com efeitos produz `POTION_CONTENTS` escalado, lingering se esse era o tipo, splash nos demais. Um `ExtractPotionProjectileEntity` do conjurador parte dos olhos −0,1 bloco, ajuste vertical −20°, velocidade 0,5 e dispersão 1. Só após `addFreshEntity` retornar verdadeiro e a mesma pilha continuar na mão, `consumeResolvedDose` troca a pilha pela cópia debitada. Acerto, potência efetiva na área e imunidades dependem do projétil e dos alvos.

## Cálculo, consumidores e resultado

Em `AbstractPotionFlaskItem.scaleEffect(ItemStack, MobEffectInstance, int)`, offsets 37–58, R e G são os níveis de Red e Glow Energy. Mesmo forçados juntos, os dois participam. Para duração original D em ticks, instantâneos conservam D. Os demais recebem `max(1, round(D × ((1 + 0,25 × R) × (1 / (1 + G)))))` com aritmética float. Amplificador de base zero vira `max(0, original + G + extra)`, inclusive em instantâneos. Extra vale 0 na bebida e `max(0, floor((poder − 100) / 100))` em `Extract.getAmplify`. Preserva ambiente e ícone. Partículas exigem visibilidade original e ausência de supressão. O tooltip também simula o cálculo, sem consumo. Não há custo adicional de mana por nível.

Com G = 3, R = 0 e sem extra, 200 ticks viram 50 e o amplificador 0 vira 3. Há outro consumidor em `item.luminousdevice.LuminousDevice.createManaRefillPlan` (81, 121). Com espaço no dispositivo e uma dose extraível de Spellcasters Flask, `utility.ManaPotionRecoveryHelper.getRecovery` exige poção comum com efeitos exclusivamente INSTANT_MANA. Para o primeiro efeito, N = amplificador + G + 1. Se N for positivo, propõe `int(25 × N + max(0, capacidade) × (0,05 × N))`, constantes de `InstantManaEffect` de Iron's Spells ’n Spellbooks 3.16.4 (#342, SHA-1 `6a3758ab1861176cebe5fb0b3b536a0b3f678213`). `tryRefillMana` limita ao máximo do dispositivo e usa a cópia com uma dose a menos. Recuperação não positiva invalida o plano.

## Estado e autoria

O conteúdo pertence à pilha em `DataComponents.CUSTOM_DATA` → `SpellcastersFlask` (`StoredItem`, `StoredDoses`, `ParticlesSuppressed`). Uma utilização ordinária custa uma dose. Para poções vanilla fora do tipo preferido, são duas, limitadas pelo saldo. A de beber prefere a poção comum e a do alquimista prefere splash ou lingering. A leitura exige saldo positivo, inclusive quando a cobrança prevista é dupla. Não há contador por jogador, pacote próprio do encantamento ou recarga autônoma. A bebida tem o usuário como fonte e alvo. No arremesso a autoria é do conjurador.

## Interoperabilidade e Mastery

A API de efeitos recebe a instância calculada. O cálculo em `scaleEffect` permite observar a troca entre intensidade e duração, isolando o uso alternativo de recarga de mana. Uma perk poderia ajustar esse parâmetro. Deduplicar Mastery por uso confirmado ou cast aceito, sem somar tooltip, efeitos individuais e impactos. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [AbstractPotionFlaskItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/AbstractPotionFlaskItem.java) · [SpellcastersFlask](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/SpellcastersFlask.java) · [AlchemistsFlask](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/AlchemistsFlask.java) · [Extract](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/extract/Extract.java) · [LuminousDevice](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/luminousdevice/LuminousDevice.java) · [ManaPotionRecoveryHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/ManaPotionRecoveryHelper.java) · [FlaskAndGuidebookGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/flask/FlaskAndGuidebookGameTests.java) · [EnchantmentAnvilGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/application/EnchantmentAnvilGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.flask.AbstractPotionFlaskItem` · SHA-256 da classe `b2750c8d705625797430aeb7905c3d9756c90f2e8d0c9d3f42d2834d2d774ff9`. SHA-256 do JSON `320065238bb2ddf9bb9207d246e85c2f2a55b516ef20f6a7b459b8b2c76da684`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, testar efeitos instantâneos e de duração ímpar, conteúdo incompatível e falha ao inserir o projétil.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
