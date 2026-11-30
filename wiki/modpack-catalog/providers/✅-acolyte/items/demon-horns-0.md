# `demon_horns_0` — armadura cosmética de cabeça — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `net.raptorzizi.acolyte.item.armor.DemonHornsItem`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado; nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

- Registry exato: `acolyte:demon_horns_0`; classe `net.raptorzizi.acolyte.item.armor.DemonHornsItem`, superclass `io.redspace.ironsspellbooks.item.armor.ExtendedArmorItem`. É uma das 31 identidades diretas; as quatro formas mantêm IDs e recursos visuais distintos, com o **mesmo** contrato de atributos.
- Tradução `item.acolyte.demon_horns_0` presente em `assets/acolyte/lang/en_us.json`; a função descrita aqui é interpretação técnica própria.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `ModItemsRegistry.<clinit>()V` | PC 40–53: `String demon_horns_0`, `DeferredRegister$Items.register` e `InvokeDynamic #2` |
| S2 | `ModItemsRegistry.lambda$static$2();` | PC 0–24: `ItemPropertiesHelper.hidden(1)`, `Rarity.COMMON`, `ArmorItem$Type.HELMET`, `modelName="demon_horns_0"`, `textureName="demon_horns_0"` |
| S3 | `DemonHornsItem.<init>(Type,Properties,String,String)V` | PC 6–48: array de 2 `AttributeContainer`, material `COSMETIC`, super `ExtendedArmorItem` |
| S4 | `DemonHornsItem.<init>` PC 16–47 | `MAX_MANA 125.0 ADD_VALUE` e `MANA_REGEN 0.35 ADD_MULTIPLIED_BASE` |
| S5 | `DemonHornsItem.supplyRenderer()GeoArmorRenderer` | PC 0–22: `GenericCustomArmorRenderer` + `CosmeticModel` |
| S6 | `CosmeticModel.getAnimationResource(ExtendedArmorItem)` | PC 0–7: animação fixa do host |

## 2. Ativação, causalidade e condições

Não há `use`, cast, trigger de ataque, custo ou cooldown nesta classe. Ativação é passiva ao equipar o slot **HELMET**, resolvida por `ExtendedArmorItem`. `ItemPropertiesHelper.hidden(1)` e `Rarity.COMMON` são argumentos do host (efeito exato **NÃO VERIFICADO** no JAR instalado).

Diferente das armaduras de arqueiro, o construtor entrega ao host **dois** `AttributeContainer` (PC 6–48): `MAX_MANA` com valor `125.0` e operação `ADD_VALUE` (PC 16–28), e `MANA_REGEN` com valor `0.35` e operação `ADD_MULTIPLIED_BASE` (PC 31–47). A segunda é multiplicação da base — **não** `+0,35` mana por tick. O cálculo final e a aplicação ao slot pertencem a `ExtendedArmorItem`/atributos do Iron's. Não somar as quatro variantes: apenas uma pode ocupar o slot de cabeça por vez, e a integração com slot cosmético/Curios não foi verificada.

Não há ramo cliente/servidor, owner, alvo externo, gasto de mana, ticking, persistência ou condição de cancelamento nesta classe.

## 3. Efeitos primários e secundários

Efeito declarado: entrega de dois modificadores de atributo ao host quando equipado. São **valores consumidos pelo host**, não cura instantânea nem dano: `MAX_MANA +125 ADD_VALUE` e `MANA_REGEN +0,35 ADD_MULTIPLIED_BASE`; a fórmula final e a aceitação pertencem ao Iron's e permanecem `physical_qa=NOT_TESTED`. Não há dano, status, projétil, AOE, movimento, knockback ou alteração de mundo nesta classe.

Apresentação: O método `supplyRenderer()` (PC 0–22) cria `GenericCustomArmorRenderer` do host com `CosmeticModel(modelName, textureName)`. O `CosmeticModel` resolve `acolyte:geo/<modelName>.geo.json`, `acolyte:textures/models/armor/<textureName>.png` e fixa `irons_spellbooks:animations/wizard_armor_animation.json`. Somente localizadores são registrados; nenhum asset é copiado.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Registry / slot | `acolyte:demon_horns_0` / `HELMET` (PC 4 do supplier) |
| Propriedades | `ItemPropertiesHelper.hidden(1)`, `Rarity.COMMON` (PC 8–14 do supplier) |
| Atributo 1 | `AttributeRegistry.MAX_MANA`, `double 125.0d`, `Operation.ADD_VALUE` (PC 16–28) |
| Atributo 2 | `AttributeRegistry.MANA_REGEN`, `double 0.35d`, `Operation.ADD_MULTIPLIED_BASE` (PC 31–47) |
| Comprimento do array | `iconst_2` em PC 6; entregue ao super em PC 48 |
| Material | Material `acolyte:cosmetic` registrado por `ModArmorMaterialRegistry.<clinit>` (PC 11–38): `makeArmorMap(0,0,0,0)` zera as quatro defesas (PC 0–65); `enchantmentValue=15`, `ARMOR_EQUIP_LEATHER`, toughness `0`, knockback resistance `0`; reparo com `Ingredient.of(Tags.Items.LEATHERS)` (`lambda$static$1`, PC 0–6). O inteiro `15` é o argumento `int` passado ao construtor `ArmorMaterial(Map,int,Holder,Supplier,List,float,float)`; não é durabilidade deduzida. |
| Unidades | `0.35` é fração da base no multiplicador do host; não é mana/tick |

Os valores são declarados no construtor; não provam que o host aceitou ou aplicou os modificadores no runtime.

## 5. Grafo técnico e consumidores

Cadeia: `ModItemsRegistry.<clinit>` → `lambda$static$2` → `DemonHornsItem.<init>` → `ExtendedArmorItem` → atributos do host; `supplyRenderer` → `GenericCustomArmorRenderer` → `CosmeticModel` → recursos `acolyte:`. Aquisição observada: crafting shaped de duas `acolyte:demon_horn` adjacentes na horizontal; a receita `data/acolyte/recipe/demon_horns.json` resulta em uma unidade desta forma. `ModItemsRegistry.DEMON_HORNS` é `List.of` das formas **1, 2 e 3** (PC 95–98); `DemonEntity.populateDefaultEquipmentSlots(RandomSource,DifficultyInstance)` sortea dessa lista quando `selectedProfile.head==null` e aplica no slot HEAD (PCs 18–60). A lista não prova conversão entre formas nem aquisição pelo jogador. Não há consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém registro, atributos declarados e nomes de render; Iron's detém `ExtendedArmorItem`, o cálculo de atributos e o renderer; vanilla/NeoForge detêm equipamento e stack. Campos locais: `modelName`/`textureName` finais. Sem NBT, componente, packet, sincronização, owner, ticking ou divergência save/memória nesta classe. Reconstruir o item não cria estado local.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Cada forma é um ID distinto; não atribuir segunda identidade nem tratar as quatro formas como acumuláveis. |
| Targeting / proteção | N/A: equipamento passivo de cabeça; sem alvo, raio ou veto de proteção. |
| Dano / cura / atributos | `MAX_MANA +125 ADD_VALUE` e `MANA_REGEN 0.35 ADD_MULTIPLIED_BASE` entregues ao host; não criar multiplicador adicional neste construtor. |
| Custos / casting / mana | N/A: sem custo de mana/XP/perk local; reparo pelo material `cosmetic`. |
| Delay / cooldown / recast | N/A: nenhum callback de uso ativo; não confundir multiplicador de regeneração com recast. |
| Movimento / animação | `CosmeticModel` com animação fixa `irons_spellbooks:animations/wizard_armor_animation.json`; Epic Fight **NÃO TESTADO**. |
| Persistência / multiplayer | Sem NBT/packet próprios; atribuição de atributos no host. Relog/morte/multiplayer **NÃO TESTADOS**. |
| Eventos / Mastery / exatamente uma liquidação | Nenhum evento local; não premiar Mastery por equipar nem liquidar recompensa por esta ficha. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Resolvido no dump SHA-exato: S1–S6 e as checagens do [dossiê](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §3. A segunda leitura crítica confirmou `iconst_2`, os dois pares valor/operação e a ausência de lógica de uso na classe. Nenhum hook ou auditor mutador foi criado.

`NOT_TESTED`: conferir o hash instalado, equipamento real em servidor dedicado, criativo/sobrevivência, troca de slot, relog, morte, multiplayer, aplicação efetiva dos atributos pelo Iron's e eventual integração com slot cosmético/Curios.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe, slot e quatro formas distintas no dump SHA-exato. | §1; [dossiê](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Construtor com dois atributos e `supplyRenderer` lidos em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | `125.0 ADD_VALUE`, `0.35 ADD_MULTIPLIED_BASE`, array 2, material `cosmetic`. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | N/A: equipamento passivo; sem alvo, área ou duração de efeito ativo. | Esta ficha, §§2–4 |
| Custos e aprendizagem | N/A: sem mana/XP/perk local; reparo pelo host. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (declaração) → Iron's (cálculo de atributos) → host (equipamento). | Esta ficha, §§5–7 |
| Grau de validação | Bytecode SHA-exato; cálculo final, QA físico e hook pendentes. | [dossiê](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §3–4 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
