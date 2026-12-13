# Magi-Compressor Gadget

**Interpretação funcional** — Converte a mana do portador em ar comprimido no cinto e oferece a reserva aos consumidores de Create.

## Identidade e recorte

O título é o nome oficial em `assets/apprenticecodex/lang/en_us.json`. Acessório Curios `apprenticecodex:magi_compressor_gadget` do Apprentice's Codex (#038), registrado em [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) por `MAGI_COMPRESSOR_GADGET` (`<clinit>`, JVM 1525). A distribuição inclui `data/curios/tags/item/belt.json` e `data/apprenticecodex/recipe/magi_compressor_gadget.json`. O pacote declara Curios API 9.6.1+1.21.1 e Iron's Spells ’n Spellbooks 3.16.4.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · Apprentice's Codex 1.0.1.1 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e conversão

O item unitário permite equipar pelo uso e rejeita encantamentos. O registro existe independentemente de Create. A receita e a entrada na aba criativa exigem `create` (#116, 6.0.10 na modlist). No setup comum, `CreateCompat` solicita a inscrição de um fornecedor em `BacktankUtil.addBacktankSupplier`. Sem o mod, a ponte retorna capacidade e ar zero, ignora escritas e dispensa a inscrição.

O callback real `ICurioItem.curioTick(SlotContext, ItemStack)` passa a `MagiCompressorGadgetChargeManager.onCurioTick`. Apenas o primeiro compressor localizado pelo Curios (mesmo identificador e índice) de um `ServerPlayer` tenta converter quando `tickCount % 10 = 0`. Cada tentativa cobre 0,5 s nominais, a 20 ticks/s. Nível de magia, alvo remoto, dano, projétil, custo inicial de equipar e recarga adicional são N/A para essa transferência passiva.

Em `Items.MagiCompressorGadget`, cada valor admite 0 a 100000 em double, lido como float. Os padrões são `manaCostPerSecond=40`, `airFillPerSecond=5` e `maxAir=50`. [convertManaToAir(ServerPlayer, ItemStack)](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/magicompressorgadget/MagiCompressorGadgetChargeManager.java) usa as seguintes etapas.

1. Capacidade `C = min(max(0, maxAir), BacktankUtil.maxAirWithoutEnchants())`. Outra classe de item produz zero. Com reserva A, espaço `R = max(0, C − A)` e parcela `P = max(0, airFillPerSecond) / 2`, qualquer um de C, R ou P não positivo encerra sem pagar.
2. O acréscimo é `Q = min(P, R)` e custa `M = max(0, manaCostPerSecond) / 2 × Q / P`. No padrão cheio de espaço, 20 de mana rendem 2,5 de ar. Com 1 de espaço, 8 de mana rendem 1 de ar.
3. Exige `MagicData` e `mana + 0,0001 ≥ M`. Mana insuficiente aborta toda a parcela. Se M for positivo, grava `max(0, mana − M)` e envia `SyncManaPacket` ao titular, exceto a `FakePlayer`. Só então pede a gravação de `A + Q` e retorna verdadeiro. O setter é void e a ponte captura `LinkageError` por operação. Falha tardia de escrita pode deixar débito sem crédito confirmado, sem compensação local.

## Ar armazenado e consumo externo

A [implementação de Create](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/create/MagiCompressorGadgetAirBridgeImpl.java) guarda o float em `DataComponents.CUSTOM_DATA`, chave `Air`, limitado a [0, C], e expõe o piso inteiro não negativo em `AllDataComponents.BACKTANK_AIR`. A leitura limita o float antigo à capacidade atual. Se o inteiro exposto (ausente vale zero) for menor que seu piso, adota o inteiro e regrava, perdendo a fração. O fornecedor procura o primeiro compressor **com reserva positiva** do `LivingEntity`, normaliza o stack e devolve uma lista de um elemento ou vazia. Pode oferecer fração abaixo de 1 com saldo visível zero. Outros consumos e o teto externo dependem de Create. A barra usa `round(13 × A / C)` para C positivo e aparece com A positivo.

O stack transporta o ar. A rotina não mantém contador adicional por dimensão nem pacote próprio de reserva. Uma redução de capacidade pode ser refletida na leitura antes da próxima gravação. Revalidação e sincronização entre inventários dependem dos componentes e de Curios.

## Interoperabilidade

As APIs existentes são o tick Curios, `MagicData` e o fornecedor de Create. O ponto observável para uma hipótese de eficiência é o cálculo de M em `convertManaToAir`. Uma perk precisaria preservar a proporção da última parcela e os dois componentes. Para Mastery, correlacionar titular, slot e tick da conversão confirmada pelo delta do saldo. Consultas da barra, oferta a Create e sincronização não geram novos créditos.

O servidor do provider decide o efeito nativo. Uma integração futura deixaria a política com Black Arcana, a progressão com RPG Skill Tree e a apresentação com Enshrouded. Nenhuma alteração de runtime nesta ficha.

## Evidência e limites

Consulte a [classe do acessório](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/magicompressorgadget/MagiCompressorGadget.java), os [parâmetros declarados](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagiCompressorGadgetServerConfig.java), os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json) e o [procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md). Para repetir a inspeção, execute `javap -classpath "$AC_JAR" -p -s -c jp.aquafactory.apprenticecodex.item.curios.magicompressorgadget.MagiCompressorGadgetChargeManager`. Em `convertManaToAir`, os offsets 140, 146 e 154 ordenam débito, sincronização e escrita. Em `compat.create.MagiCompressorGadgetAirBridgeImpl.getStoredAir`, 34 e 47 mostram piso e reconciliação.

A fonte inclui [EquipmentGameTests de conversão](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/magicompressor/EquipmentGameTests.java). Execução de GameTests, configuração efetiva, datapacks e resultado em sessão real — **NÃO VERIFICADO**. Na QA física, comparar duas cópias, o último crédito parcial, o consumo externo seguido de reload com teto menor e a ausência de Create.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
