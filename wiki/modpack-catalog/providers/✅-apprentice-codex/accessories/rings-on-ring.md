# Ring-Bearing Ring

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Troca capacidade de mana por um espaço adicional para anel comum.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `RINGS_ON_RING` → `apprenticecodex:rings_on_ring`. Encaixe declarado em `data/curios/tags/item/rings.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Curios consulta os modificadores ao equipar. Aceita pedido de uso direto, condicionado ao inventário e às tags. Só retorna modificadores quando `slotContext.identifier()` coincide exatamente com `CuriosSlotConstants.RINGS`, ou seja, `rings` no plural. Espaço genérico não aciona o par.

## Efeitos e parâmetros

O ID do slot é aplicado por `CuriosApi.addSlotModifier` a `Curios.RING_SLOT` (`ring` singular) com +1 e a `AttributeRegistry.MAX_MANA` com −50, ambos `ADD_VALUE`. Cada ID distinto pode contribuir. O saldo presente de mana não é debitado por este método. Sem alvo externo, cast, dano, recarga, área ou gasto por tick, pois ambos são ajustes passivos de equipamento.

## Autoria, estado e rede

Afeta o portador enquanto reconhecido no slot. Os modificadores são calculados na consulta e geridos pelo inventário Curios, sem componente de carga nem pacote próprio no acessório. Quantidade final de slots, limites de mana e remoção dos itens excedentes dependem do host.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [RingsOnRing](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/RingsOnRing.java) — `getAttributeModifiers(SlotContext, ResourceLocation, ItemStack)` @0–55, `canEquipFromUse(SlotContext, ItemStack)` @0–1.

## Interoperabilidade e validação

A API de slots existe. Alterar capacidade ou penalidade seria uma decisão de perk que precisa respeitar os dois identificadores e a reversão na troca. Mastery não deve premiar consultas repetidas de atributo. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, comparar os slots plural, singular e universal, duas cópias, equipamento com mana baixa e remoção com anel extra.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
