# Large Mug

**Encantamento** · `apprenticecodex:large_mug` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.large_mug` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Aumenta o número máximo de doses guardadas.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/large_mug.json` usa `#apprenticecodex:flask_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/flask_enchantable.json` abrange 2 ID(s) de `apprenticecodex` após resolver referências locais.

- `spellcasters_flask`, `alchemists_flask`

Nível normal `L = 1…4`, peso 10, custo de bigorna declarado 1. A janela de seleção vai de `1 + 10 × (L − 1)` a `51 + 10 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Sem grupo de exclusão próprio.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.LARGE_MUG` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

Em `item.flask.AbstractPotionFlaskItem`, a encantabilidade é 10. `supportsEnchantment` aceita o resultado herdado ou o conjunto próprio, e `isBookEnchantable` exige permissão da superclasse e suporte a todas as chaves do livro. `SpellcastersFlask` acrescenta Guzzle às três opções comuns. A capacidade disponível e os efeitos são consultados na pilha usada.

## Cálculo, consumidores e resultado

`getMaxStoredDoseCount(ItemStack)` calcula `8 + 2 × L` doses na Spellcasters Flask e `16 + 4 × L` na Alchemists Flask, via sobrescritas de `getBaseStoredDoseCapacity` e `getLargeMugBonusPerLevel`. No IV, 16 e 32 doses. Não há outro teto local. Em transferências fluidas cada dose equivale a 250 mB. O novo limite não produz conteúdo.

`getStoredDoseCount` (17–20) devolve o menor entre saldo bruto não negativo e limite. `previewTransfer` (66–81) considera espaço e oferta do caldeirão. `copyWithAddedDosesInternal` (31–38) limita a cópia. `normalizeStoredDosesToCapacity` no tick de inventário do servidor e durante uso limpa conteúdo inválido e grava saldo já reduzido se o limite cair. Assim a remoção pode descartar definitivamente excedentes. N/A para alvo espacial, mana e duração por se tratar de armazenamento.

## Estado e autoria

O conteúdo pertence à pilha em `DataComponents.CUSTOM_DATA` → `SpellcastersFlask` (`StoredItem`, `StoredDoses`, `ParticlesSuppressed`). Uma utilização ordinária custa uma dose. Para poções vanilla fora do tipo preferido, são duas, limitadas pelo saldo. A de beber prefere a poção comum e a do alquimista prefere splash ou lingering. A leitura exige saldo positivo, inclusive quando a cobrança prevista é dupla. Não há contador por jogador, pacote próprio do encantamento ou recarga autônoma.

## Interoperabilidade e Mastery

A consulta pública `getMaxDoseCapacity(ItemStack)` expõe capacidade. Alterar o teto por perk pode truncar o saldo salvo. Mastery deve observar só uma transferência efetivamente gravada, ignorando prévias e leituras de inventário. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [AbstractPotionFlaskItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/AbstractPotionFlaskItem.java) · [SpellcastersFlask](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/SpellcastersFlask.java) · [AlchemistsFlask](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/AlchemistsFlask.java) · [FlaskAndGuidebookGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/flask/FlaskAndGuidebookGameTests.java) · [EnchantmentAnvilGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/application/EnchantmentAnvilGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.flask.AbstractPotionFlaskItem` · SHA-256 da classe `b2750c8d705625797430aeb7905c3d9756c90f2e8d0c9d3f42d2834d2d774ff9`. SHA-256 do JSON `c4cc275011c45e4356b3aa2ed5e91ec411b9494eeb466c923f253d91618481e1`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, reduzir o nível com saldo máximo, recarregar a pilha e comparar armazenamento e simulação de transferência.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
