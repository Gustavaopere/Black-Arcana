# Atelier Station

**`apprenticecodex:atelier_station`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.atelier_station`). Interpretação funcional em português — coleta poções filtradas, abastece frascos locais e atende um jogador à frente.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/atelier_station.json` produz 1 por operação. Padrão `BMR/SSS/F F` com B = `apprenticecodex:spellcasters_flask`, F = `#minecraft:wooden_fences`, M = `irons_spellbooks:magic_cloth`, R = `minecraft:blaze_rod`, S = `#minecraft:wooden_slabs`.

`AtelierStationMenu` opera em cinco slots de um `AbstractPotionFlaskItem` cada e seis filtros. No servidor os botões 0–5 copiam o representante do cursor para o respectivo filtro, 6–11 limpam. `copyFilterItem` extrai o conteúdo de frasco ou copia um item unitário compatível (poção comum, arremessável ou prolongada, SimpleElixir, FireAleItem ou NetherwardTinctureItem). Filtrar não gasta o modelo. Item e componentes devem coincidir.

`AtelierStationBlockEntity.serverTick` agenda coleta a cada 20 ticks na fase `floorMod(Long.hashCode(pos.asLong()), 20)` e exportação dez ticks depois, módulo 20. O tanque comum comporta 16000 mB, ou 64 doses de 250 mB. A normalização descarta frações de dose e limita o volume a 0–16000. Comparador zero se vazio, senão `clamp(1 + floor(14 × mB / 16000), 1, 15)`.

1. Com filtro e espaço, percorre um cubo inclusivo de ±2 blocos em X, Y e Z, exceto a origem e posições descarregadas. No caldeirão de alquimista de Iron's procura de cima para baixo o primeiro fluido com representante aceito. Simula drenagem e depois executa, contabilizando o volume efetivo normalizado. No [Alchemy Brewer](alchemy-brewer.md) exige ID de poção registrado, garrafa representativa aceita e uma dose disponível. `extractTankPotion` precisa retornar volume positivo. Cada fonte fornece até o mínimo entre espaço e saldo em doses completas.
2. Toda coleta bem-sucedida estende `FlaskSupplyCooldownUntil` até pelo menos agora +20. Na fase de exportação, esse prazo bloqueia apenas o enchimento dos cinco frascos internos. Primeiro completa por representante e depois sorteia uniformemente uma entrada de líquido compatível por frasco ainda vazio, com probabilidade 1/N entre os N tipos disponíveis elegíveis. Retira até o mínimo entre saldo e capacidade livre. Exige cópia preenchida válida e débito positivo.
3. Mesmo durante a espera busca o jogador vivo não espectador mais próximo do centro por distância quadrática, preservando o primeiro em empate. A caixa de consulta avança 8 blocos na direção horizontal `FACING`, com ±8 lateralmente e ±8 na vertical, sem teste de visada. Não tenta o segundo se o primeiro não puder receber. Varre `Inventory.items` por índice, apenas frascos com representante válido e capacidade livre. Completa primeiro do tanque e depois dos frascos internos compatíveis por ordem de slot. Nessa segunda etapa `extractDoseCountFromStoredFlasks` já reduz as fontes antes da cópia final do destino. Não há estorno explícito se esta falhar.

Não há proprietário registrado. A entidade salva e sincroniza `Flasks`, `Filters`, `StoredFluids` (Item e Amount) e o prazo, reparado por `PersistentGameTimeSanitizer`. A retirada atualiza o inventário e o menu do jogador. `AtelierStationFluidEffectPacket` é visual, enviado até 48 blocos. A remoção solta frascos e não engarrafa o tanque.

Dano, alvo vivo, nível de magia, mana, recarga, duração de status e projétil próprios são N/A nesta operação de inventário.

## Interoperabilidade

A API de fluidos do caldeirão distingue simulação e execução. Uma perk de alcance afetaria `createPlayerSupplyAabb` e a disputa entre jogadores. Exigir transferência efetiva antes de considerar Mastery, sem crédito adicional por filtro, partícula ou cada fonte do mesmo abastecimento. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [AtelierStationBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/atelierstation/AtelierStationBlockEntity.java) · `serverTick(Level, BlockPos, BlockState, AtelierStationBlockEntity)` · 72 → `collectFromNearbySources`, 104 → `exportToFlaskStorage`, 116 → `supplyNearestPlayer`.
- [AtelierStationBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/atelierstation/AtelierStationBlockEntity.java) · `collectFromCauldron(ServerLevel, AlchemistCauldronTile)` · 90 → `drainMatchingFluid`, 120 → `drainMatchingFluid`, 147 → `insertStoredFluid`.
- [AtelierStationBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/atelierstation/AtelierStationBlockEntity.java) · `supplyNearestPlayer(ServerLevel, BlockState)` · 165 → `consumeStoredFluid`, 199 → `extractDoseCountFromStoredFlasks`, 291 → `broadcastChanges`.

Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Testar empate de distância, frasco incompatível, nova coleta a cada ciclo, inventário simultâneo e persistência após descarregar chunk.
