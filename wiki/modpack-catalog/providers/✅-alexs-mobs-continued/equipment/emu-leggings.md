# Emu Leggings

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

Item `alexsmobs:emu_leggings`, AMItemRegistry.<clinit> @1562–1573 bootstrap161 -> lambda$static$66 Code `3efd7b5d2a0b18db309c3f2807c6dd65ddbb11acb950d8e7d4d7ccd1c3939e0a`: new ItemModArmor(EMU_ARMOR_MATERIAL,LEGGINGS). AMItemRegistry class SHA-256 `739e00a4421a01af6e85d44885c708c618ba5e7ce6ccafd55e749e5b3a293b40`, <clinit> Code `4dc3e8f5633bf7c1ec4651822f3b62b73a3594673826389a10c6f9239a855eb4`.

## Comportamento e parâmetros

ServerEvents class SHA-256 `4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634`, onLivingDamageEvent(Lnet/neoforged/neoforge/event/entity/living/LivingIncomingDamageEvent;)V Code `bf6c9480377e4598381948b289a9c51137394f995af9bc34d2303926849c92c1`. @372–385 consulta vítima e slot LEGS, exige stack não vazio; @388–409 compara item exato AMItemRegistry.EMU_LEGGINGS; @412–422 DamageSource.is(DamageTypeTags.IS_PROJECTILE); @425–442 vítima.getRandom().nextFloat(), convertido a double, compara estritamente < AMConfig.emuPantsDodgeChance; @445–447 solicita event.setCanceled(true), @450 retorna. Não exige Player nem classe Projectile no ramo; não há teste explícito de valor de dano positivo. Sem garantia de dispatch ou aceitação final sob outros mods. A solicitação de cancelamento ocorre depois de outros ramos do mesmo handler (multiplicador Mimicube, Soulsteal, retaliação Spiked Turtle Shell; certos ramos anteriores cancelam e retornam). Não prometer que a esquiva impede efeitos já executados.

Config: AMConfig.<clinit> Code `49a2464e24f80e2d045b70e2b92fe08f967b24f021d72745d9a1cb09bb75fc16` @985–988 inicializa 0.44999998807907104; CommonConfig.<init> Code `d755b2b14f83001d4d4dd78fb8f9a313898d8915daaa1e568a42e530846e4cf8` @614–632 emuPantsDodgeChance default .45, faixa 0–1, descrição chance de esquivar dano por projétil. AMConfig.bake Code `b89468d06d8df2a9b46a400a2d51e6999bea76170216f03fcaf4d8f15b096066` @3843–3858 lê DoubleValue. Chance stock nominal 45%, valor configurado efetivo não verificado. Sem cooldown adicional no ramo.

Material emu @338–377: fator9, defesa [4,4,4,4], encantabilidade20, som equip leather, toughness0.5, knockback0. Host ArmorItem$Type LEGGINGS ordinal2, base15; ItemModArmor ctor Code `efaa50886e939ab516b91f6b31a441191d56b6fe47f9aae2ee8a66ff8748a331` usa host getDurability(fator), 135. getDefaultAttributeModifiers Code `ecc022e65acf77af02f9e993436c2b7f995bff84f113cd972816c20ec006bced` não seleciona builder especial de outros materiais para EMU.

## Targeting, custos e integração

Vítima LivingEntity com item no slot LEGS, dano marcado pela tag de tipo. Sem AOE, alcance ou cast. Receita FKF/K K/F F = 4 feathers e 3 kangaroo hides, SHA-256 `99df7305b1716dbb596f713a247b1126919367165cdc2fa0289c1c2f49dbb3c9`. O ramo não consome item, energia, durabilidade extra ou mana; desgaste normal da armadura é responsabilidade host. Preservar RNG, tag, ordem e cancelamento; evento é boundary observável, não autorização de hook mutador. Objeto independente de interoperabilidade de defesa, sem nova raiz sobrenatural estrita.

Evidência adicional de config: CI [48654038711](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48654038711), artifact 16461571566, HEAD `b7859ed211aab6dae4c7210ecf72f6f7fc224faa`, grupo leafcutter_config_boundaries; ZIP SHA-256 `617c1cef78f229a65d7305b82162cd6d0dc718a7504b5efb3aea0318e2d8f4cb`, JSON `880ec3593c0cb3e60e57b40e1f31e5b2e254ed7b7434dc157c283aa7214f1ada`. Recalculados.

## Proveniência e reprodução

Publisher 2.1.13, Minecraft 1.21.1/NeoForge, mod ID alexsmobs, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Modlist documentada; instalação atual não revalidada. Histórico 2.3.0 não equivale ao artefato de referência. [Proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

- CI [48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350), artifact [16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`; ZIP `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, interoperability-followup.json `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f` (SHA-256), grupos remaining_cross_domain_triage / spiked_shell_consumers.
- CI [36949047824](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824), artifact 11202548934, HEAD `59cb7ffaba397a84f64d047be4b51096e5a392e7`; ZIP SHA-256 `e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d`; javap-all-item-bytecode.txt `16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07`, recipes-json.txt `311985e03f41e5d5c2b3a01629f2d09c25e32f88c9e245b54b420bca355a64e3`. Corpos factory/material e receita extraídos, não inferidos de tooltip.
- CI [48677867940](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48677867940), artifact 16469479390, ZIP `3f46dde0ba8922a3a00b24805f5b3ae10d1592fd88cf52f9c3d76ae6612a60fc`, JSON `7e2bf8a96c6be75b721d77cd97680489d76babaff1f47f87cd9830dd4d0304a2`; censo de classe/método SHA-exato. Host artifact 16470084779 ZIP `b83c23f3e2f8fcc15e773d5976a27d0a855310bb17bbbb9832dc058a800156f5`, JSON `b2908f63eef7b84c586f2d9c32212cbbd3db4722592ebbdcd8775154a9a08625`, NeoForge 21.1.250.
- CI [47958176159](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47958176159), artifact 16123428326; ZIP `603ae9fe7aa55c39d1e483a425f00da0a24deb8786f694d2171716d2a437460f`, host-followup.json `d900775a8de16c2c13f7b7cb256972d7a2b7bd08a559e04e9a196f385e1cb917`. Host ArmorItem$Type e LivingEntity.travel. Hashes recalculados nesta revisão.
- Reproduzir o auditor `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` e `--host-followup-output` nos HEADs respectivos; revisar os corpos e offsets, não apenas a assinatura.

**Estado:** contrato técnico estático N2, não homologação de perk mutador. NO_MUTATION / mutating_hook NOT_VERIFIED / runtime_dispatch NOT_VERIFIED / physical_qa NOT_TESTED / universo integral aberto.
