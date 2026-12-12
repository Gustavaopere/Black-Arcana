# Crocodile Chestplate

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

Item `alexsmobs:crocodile_chestplate`, AMItemRegistry.<clinit> @806–817 bootstrap 107 -> lambda$static$12: new ItemModArmor(CROCODILE_ARMOR_MATERIAL,CHESTPLATE). AMItemRegistry class SHA-256 `739e00a4421a01af6e85d44885c708c618ba5e7ce6ccafd55e749e5b3a293b40`, <clinit> Code `4dc3e8f5633bf7c1ec4651822f3b62b73a3594673826389a10c6f9239a855eb4`; factory Code `7b6f0eaab61d165971a7a5087b5c42c9b86e0183ab15421131aa7edabf909b4a`.

## Comportamento, parâmetros e cadeia causal

ItemModArmor class SHA `83ed22e327084287a415ee10478c4e77eaa92be400002dd784a36659af4db6bd`, getDefaultAttributeModifiers Code `ecc022e65acf77af02f9e993436c2b7f995bff84f113cd972816c20ec006bced` seleciona buildAMModifiers para material CROCODILE; buildAMModifiers Code `167209d56e486b9ace389842c884ab64646a49f11d59e7db1046c542e3f83f18`. @0–22 EquipmentSlotGroup.bySlot(amType.getSlot()) e ID ARMOR_MODIFIERS[ordinal]; @27–82 ARMOR e ARMOR_TOUGHNESS ADD_VALUE; @83–130 knockback apenas se positivo e não Flying Fish. @131–144 resolve holders; @146–179 identidade CROCODILE e swim holder não nulo → adiciona **+1 ADD_VALUE** a swim speed no grupo CHEST. AMPlatform.swimSpeed Code `e41eb41a6a81f8cb73298d9f1dbcce415094c16cb3902a91fab16b06aa8f904e` retorna NeoForgeMod.SWIM_SPEED (cadeia também evidenciada em [Flying Fish Boots](flying-fish-boots.md)).

Material crocodile @40–78: fator22, array defesa [2,5,7,3], encantabilidade25, som equip turtle, toughness1, knockback0. AMArmorMaterial.getDefenseForType indexa por ordinal. **A defesa CHESTPLATE é 5, não 7:** host ArmorItem$Type.<clinit> Code `cf1119d399347f5cc4b26e2e98ad654463d80aa453713278e4f86ef3fd2a6c3b` confirma HELMET=0, CHESTPLATE=1, LEGGINGS=2, BOOTS=3, BODY=4. Construtor ItemModArmor Code `efaa50886e939ab516b91f6b31a441191d56b6fe47f9aae2ee8a66ff8748a331` usa host ArmorItem$Type.getDurability(I)I Code `64d873df9f8a7c9f229241c6d6a2f1951f528f249abf63c1d6ed7333e29d2ca7` (base16×fator22=352), não a ordem antiga de arrays vanilla.

Host LivingEntity.collectEquipmentChanges Code `cc0339efc102ab7cd54496430a20ea76510d1493f99dbe5abfbf94d779eed115`: lambda$7 Code `397a1a7c76523badd7bba9642fa47a7abc62a9eb0e89ca33c6b2e3b6c2a6404c` remove modificador se instância existir; lambda$8 Code `9baa5426f14accb360198e3a6c05bb508913875cfdf8f07ddd7bb739c2775fac` remove por ID e adiciona modificador transitório se instância existir. LivingEntity.travel(Vec3)V Code `84a2d89d21070f6da090ec621228175f8ec0754d28556d2342f3cad6e0e77b9e` @248–265 multiplica coeficiente de movimento aquático pelo valor efetivo de SWIM_SPEED antes de moveRelative. +1 é incremento aditivo no atributo, não promessa de velocidade final exatamente duplicada.

## Targeting, custos, integração

Portador CHEST, holder/instância válida; sem alvo externo, AOE, magia ativa ou contador próprio. Receita: 8 crocodile_scute, pattern S S/SSS/SSS, SHA-256 `a38310ed2a0787c26c1f3027b5c918db43dc34bb3767ee7d731b0563453e7ad1`. Sem consumo, cooldown ou desgaste adicional no builder; durabilidade ordinária não equivale a custo de magia. Tag de reparo existente no censo; conteúdo não necessário ao efeito aquático nem presumido. Autoridade de slot, modifiers e travel permanece provider/host. Não adicionar um segundo modifier de perk sem integração homologada. Objeto independente para interoperabilidade ampla, não nova raiz sobrenatural estrita.

## Proveniência e reprodução

Publisher 2.1.13, Minecraft 1.21.1/NeoForge, mod ID alexsmobs, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Modlist documentada; instalação atual não revalidada. Histórico 2.3.0 não equivale ao artefato de referência. [Proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

- CI [48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350), artifact [16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`; ZIP `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, interoperability-followup.json `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f` (SHA-256), grupos remaining_cross_domain_triage / spiked_shell_consumers.
- CI [36949047824](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824), artifact 11202548934, HEAD `59cb7ffaba397a84f64d047be4b51096e5a392e7`; ZIP SHA-256 `e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d`; javap-all-item-bytecode.txt `16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07`, recipes-json.txt `311985e03f41e5d5c2b3a01629f2d09c25e32f88c9e245b54b420bca355a64e3`. Corpos factory/material e receita extraídos, não inferidos de tooltip.
- CI [48677867940](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48677867940), artifact 16469479390, ZIP `3f46dde0ba8922a3a00b24805f5b3ae10d1592fd88cf52f9c3d76ae6612a60fc`, JSON `7e2bf8a96c6be75b721d77cd97680489d76babaff1f47f87cd9830dd4d0304a2`; censo de classe/método SHA-exato. Host artifact 16470084779 ZIP `b83c23f3e2f8fcc15e773d5976a27d0a855310bb17bbbb9832dc058a800156f5`, JSON `b2908f63eef7b84c586f2d9c32212cbbd3db4722592ebbdcd8775154a9a08625`, NeoForge 21.1.250.
- CI [47958176159](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47958176159), artifact 16123428326; ZIP `603ae9fe7aa55c39d1e483a425f00da0a24deb8786f694d2171716d2a437460f`, host-followup.json `d900775a8de16c2c13f7b7cb256972d7a2b7bd08a559e04e9a196f385e1cb917`. Host ArmorItem$Type e LivingEntity.travel. Hashes recalculados nesta revisão.
- Reproduzir o auditor `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` e `--host-followup-output` nos HEADs respectivos; revisar os corpos e offsets, não apenas a assinatura.

**Estado:** contrato técnico estático N2, não homologação de perk mutador. NO_MUTATION / mutating_hook NOT_VERIFIED / runtime_dispatch NOT_VERIFIED / physical_qa NOT_TESTED / universo integral aberto.
