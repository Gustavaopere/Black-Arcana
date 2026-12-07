# `warrior_tier2_chestplate` — armadura cosmética de warrior — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `net.raptorzizi.acolyte.item.armor.WarriorArmorItem`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`); nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

- Registry exato: `acolyte:warrior_tier2_chestplate`; classe `net.raptorzizi.acolyte.item.armor.WarriorArmorItem`, superclass `io.redspace.ironsspellbooks.item.armor.ExtendedArmorItem`. É uma das identidades diretas mapeadas no [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json); o sufixo `tier2` nomeia apenas uma família visual e **não** cria magia, perk ou atributo novo (`+0` spells standalone sob Acolyte).
- Tradução dedicada ausente em `assets/acolyte/lang/en_us.json` (`item.acolyte.warrior_tier2_chestplate` não declarado); a descrição funcional abaixo é interpretação técnica própria, não texto oficial. A exibição em jogo depende de fallback do cliente e está `NÃO VERIFICADA` aqui.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `ModItemsRegistry.<clinit>()V` | PC 216–232: `String warrior_tier2_chestplate`, `DeferredRegister$Items.register` e `InvokeDynamic #13` |
| S2 | `ModItemsRegistry.lambda$static$13();` | PC 0–24: `ItemPropertiesHelper.hidden(1)`, `Rarity.COMMON`, `ArmorItem$Type.CHESTPLATE`, `modelName="warrior_armor"`, `textureName="warrior_armor_tier2"` |
| S3 | `WarriorArmorItem.<init>(Type,Properties,String,String)V` | PC 0–24: `ModArmorMaterialRegistry.COSMETIC`, `iconst_0` + `anewarray AttributeContainer`, super `ExtendedArmorItem`, campos `modelName`/`textureName` |
| S4 | `WarriorArmorItem.supplyRenderer()GeoArmorRenderer` | PC 0–22: `GenericCustomArmorRenderer` + `CosmeticModel(modelName, textureName)` |
| S5 | `CosmeticModel.getAnimationResource(ExtendedArmorItem)` | PC 0–7: `irons_spellbooks:animations/wizard_armor_animation.json` |

## 2. Ativação, causalidade e condições

O item não declara `use`, cast, trigger de ataque, custo, cooldown nem gate de progressão. A única ativação é passiva: o slot `CHESTPLATE` é passado ao construtor e resolvido por `ExtendedArmorItem`/atributos do host; esta classe não executa lógica própria ao equipar. Os argumentos `ItemPropertiesHelper.hidden(1)` e `Rarity.COMMON` pertencem ao Iron's; o efeito exato do helper no JAR instalado está **NÃO VERIFICADO** aqui.

O construtor entrega um array de comprimento **0** de `AttributeContainer` (`iconst_0` em PC 6 / `anewarray` em PC 7): nenhum modificador local de mana, regeneração, escola, dano, resistência ou velocidade. Não há ramo cliente/servidor, permissão, condição de cancelamento ou retorno de sucesso nesta classe.

Consumidores de equipamento observados em recurso: os arquétipos `demon/warrior.json` e `human/warrior.json` referenciam `acolyte:warrior_tier2_chestplate` em `equipment.chest` de perfis com pesos e tiers, aplicados pelo pipeline de arquétipo — nunca por esta classe. Ver [Archetype Loadout Pipeline](../systems/archetype-loadout-pipeline.md) e as fichas de entidades correspondentes. O ID também pertence à lista `ModItemsRegistry.WARRIOR_TIER2` (`List.of`, PC 229`), usada como roster de loadout; a lista não cria efeito por si mesma.

## 3. Efeitos primários e secundários

**Efeito local declarado: nenhum.** A classe apenas delega ao host os atributos derivados do material `cosmetic` e um array vazio; portanto **0** bônus customizado de mana/escola/dano. Não há dano, cura, status, controle, projétil, AOE, teleporte, summon, knockback, alteração de bloco ou persistência própria.

Equipar é uma solicitação ao sistema de atributos do host, não um efeito aceito medido: o resultado em jogo permanece `physical_qa=NOT_TESTED`. Nenhum resultado de aplicação é escrito por Acolyte.

Apresentação: O método `supplyRenderer()` (PC 0–22) cria `GenericCustomArmorRenderer` do host com `CosmeticModel(modelName, textureName)`. O `CosmeticModel` resolve `acolyte:geo/<modelName>.geo.json`, `acolyte:textures/models/armor/<textureName>.png` e fixa `irons_spellbooks:animations/wizard_armor_animation.json` (`getAnimationResource(ExtendedArmorItem)`, PC 0–7). Somente localizadores são registrados; nenhum asset é copiado.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Registry / slot | `acolyte:warrior_tier2_chestplate` / `ArmorItem$Type.CHESTPLATE` (PC 4 do supplier) |
| Propriedades | `ItemPropertiesHelper.hidden(1)`, `Rarity.COMMON` (PC 8–14 do supplier) |
| Nomes de render | `modelName=warrior_armor`, `textureName=warrior_armor_tier2` (PC 17–19 do supplier) |
| Atributos locais | `new AttributeContainer[0]`; nenhuma fórmula ou multiplicador nesta classe |
| Material | Material `acolyte:cosmetic` registrado por `ModArmorMaterialRegistry.<clinit>` (PC 11–38): `makeArmorMap(0,0,0,0)` zera as quatro defesas (PC 0–65); `enchantmentValue=15`, `ARMOR_EQUIP_LEATHER`, toughness `0`, knockback resistance `0`; reparo com `Ingredient.of(Tags.Items.LEATHERS)` (`lambda$static$1`, PC 0–6). O inteiro `15` é o argumento `int` passado ao construtor `ArmorMaterial(Map,int,Holder,Supplier,List,float,float)`; não é durabilidade deduzida. |
| Arquétipos | `demon/warrior.json` e `human/warrior.json` |
| Unidades | Sem duração, alcance ou tick próprios nesta família |

Os números acima são valores construídos no bytecode. Não garantem cast aceito, dano, custo ou aplicação de atributo no runtime real.

## 5. Grafo técnico e consumidores

Cadeia: `ModItemsRegistry.<clinit>` → `lambda$static$13` → `WarriorArmorItem.<init>` → `ExtendedArmorItem` (Iron's) → atributos/equipamento do host; em paralelo, `supplyRenderer` → `GenericCustomArmorRenderer` → `CosmeticModel` → recursos `acolyte:` e animação `irons_spellbooks:`. Produtores de equipamento observados em recurso: os arquétipos `demon/warrior.json` e `human/warrior.json`. Consumidor adicional: roster `ModItemsRegistry.WARRIOR_TIER2`. Não há consumidor Black Arcana na `main`; o ID não cria identify própria nem segundo despacho.

## 6. Autoria, estado e persistência

Acolyte detém o registro, o slot, os nomes de render, o roster de tier e a política de atributos vazia; Iron's detém `ExtendedArmorItem`, atributos derivados e renderer; Minecraft/NeoForge detêm inventário, equipamento e liquidação vanilla. Campos locais: apenas `modelName`/`textureName` finais (PC 13–21 do construtor). Não há NBT, componente, packet, sincronização, serializer, ticking, owner/caster lógico ou divergência save/memória nesta classe. A stack e a durabilidade pertencem ao host; reconstruir o item não cria estado local.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Item registrado, não magia aprendível; RPG Skill Tree deve observar o ID apenas como equipamento cosmético, sem segunda identidade. O roster de tier é dados do provider, não gate implementado. |
| Targeting / proteção | N/A: sem alvo, raio, linha de visão, filtro ou veto de proteção; equipamento passivo no slot CHESTPLATE. |
| Dano / cura / atributos | Array vazio e defesas 0: nenhum bônus local. Não criar multiplicador ou segundo proc ao equipar. |
| Custos / casting / mana | N/A: sem custo de mana/XP/perk; reparo e encantamento pertencem ao host via material `cosmetic`. |
| Delay / cooldown / recast | N/A: nenhum callback de uso ativo nesta classe; cooldowns do host não são alterados. |
| Movimento / animação | Renderer GeckoLib do host com `CosmeticModel`; animação fixa do Iron's. Compatibilidade Epic Fight **NÃO TESTADA**. |
| Persistência / multiplayer | Sem NBT ou packet próprios; stack/atributos no host. Relog, morte e multiplayer **NÃO TESTADOS**. |
| Eventos / Mastery / exatamente uma liquidação | Nenhum evento local; não premiar Mastery por equipar e não liquidar recompensa por esta ficha. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Resolvido no dump SHA-exato (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`): S1–S5 e as checagens do [dossiê](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §3. A segunda leitura crítica confirmou `iconst_0`/`anewarray` no construtor, os mesmos campos `modelName`/`textureName` de `ArcherArmorItem`, o tipo de slot, a família visual `warrior`, o tier `tier2` e a ausência de chave de idioma dedicada para este ID. Nenhum auditor, gateway ou hook foi criado.

`NOT_TESTED`: conferir o hash instalado, equipamento em servidor dedicado, criativo/sobrevivência, troca de slot, relog, morte, multiplayer, o efeito real do `ItemPropertiesHelper.hidden(1)` no Iron's instalado e o texto exibido na ausência de tradução. Ausência de cooldown explícito nesta classe não certifica ausência de cooldown herdado/do host.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe, supplier, roster de tier e família visual no dump SHA-exato; +0 magias próprias. | §1; [dossiê](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Slot passivo, helper/raridade e array vazio lidos em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | CHESTPLATE, `hidden(1)`, COMMON, defesas 0, enchant 15, toughness/knockback 0, tag LEATHERS. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | N/A: equipamento passivo; sem alvo, área ou duração de efeito ativo. | Esta ficha, §§2–4 |
| Custos e aprendizagem | N/A: sem mana/XP/perk local; reparo pelo host. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (registro/render) → Iron's (`ExtendedArmorItem`) → host (equipamento). | Esta ficha, §§5–7 |
| Grau de validação | Bytecode SHA-exato; QA físico e hook mutador pendentes. | [dossiê](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §3–4 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
