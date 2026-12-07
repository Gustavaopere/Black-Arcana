# Antler Headdress

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:moose_headgear`.
- Registro binário: AMItemRegistry.<clinit> @1128–1139; factory $35.
- Classes/declaracões relevantes: Registro de item confirmado; ItemModArmor candidato, consumidor ainda não isolado..

## Comportamento e escopo

Dossiê §6.4: knockback em ataque. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Localizar evento produtor e fórmula/condições, sem presumir bônus de atributo. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Consumidor de ataque no binário

Factory `$35` Code `5918dcbc230c6b5310a434d734552df6684554ec1386ffeeb762be76185c09b3`, ItemModArmor MOOSE no slot HEAD. `ServerEvents.onPlayerAttackEntityEvent(AttackEntityEvent)V` Code `d3b868fe9f3e5dfc8facd0da51c849382ec6ec0e8f69dac545851acc48a21dc0` @0–75 exige alvo LivingEntity, item exato MOOSE_HEADGEAR equipado em HEAD do Player atacante. Solicita AMCompat.knockback(alvo, 1.0, sin(yaw*0.017453292f), -cos(yaw*0.017453292f)). Nenhum custo ou cooldown próprio nessa janela, e não exige sucesso de dano por hurt nesse ramo; não confundir o evento de tentativa com ataque confirmado. Restam helper, dispatch host, material/atributos e aquisição.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.

## Fechamento N2 — evidência complementar SHA-exata

Os estados PARTIAL das seções anteriores são históricos e superados neste escopo. 

- **identity:** Registro alexsmobs:moose_headgear; factory $35 Code 5918dcbc230c6b5310a434d734552df6684554ec1386ffeeb762be76185c09b3; ItemModArmor MOOSE HEAD.
- **behavior:** ServerEvents.onPlayerAttackEntityEvent(AttackEntityEvent)V Code d3b868fe9f3e5dfc8facd0da51c849382ec6ec0e8f69dac545851acc48a21dc0 @0–75: alvo LivingEntity e MOOSE_HEADGEAR em HEAD; AMCompat.knockback delega LivingEntity.knockback (Code 7b8dd6676afa9a727331adcd560e768b2fb3ec27f61ea4a417653a3e7cb594c4).
- **parameters:** Força solicitada 1.0, direção sin(yaw*0.017453292f), -cos(yaw*0.017453292f). Separadamente buildAMModifiers @220–252 adiciona ATTACK_KNOCKBACK +2 ADD_VALUE, ARMOR +3 e ARMOR_TOUGHNESS +0.5 (não soma automática da força do evento com o atributo). Material @127–166 scalar19, defesa [3,3,3,3], enchantability21, toughness0.5, knockbackResistance0.
- **targeting:** Player atacante e alvo LivingEntity do AttackEntityEvent; tentativa, não prova de dano confirmado. Host aplica resistência e movimento; ver effects/knockback-resistance.md.
- **costs:** Receita AIA/S S (2 moose_antler, c:ingots/iron, 2 c:strings), SHA 7389eff07b2f19bbbf81f1d54b8122d9db37d94444ff6bf769d76fc8f2fed195; Type.HELMET.getDurability(19); nenhum mana, dano, consumo ou cooldown próprio no ramo.
- **integration:** Pontos observáveis: builder de atributos e solicitação de knockback antes da delegação. Manter autoria do Player e autoridade do host; não reexecutar efeito nem presumir hit confirmado. NO_MUTATION; hook/dispatch NOT_VERIFIED; QA NOT_TESTED.
- **validation:** CI 47890804971/jobs 146880210628 (native) e 146880211227 (host), SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, ZIP SHA-256 3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26, interoperability-followup.json SHA-256 dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7; host 16090294334 ZIP SHA-256 b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745, host-followup.json SHA-256 5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0, NeoForge 21.1.250. Hashes recalculados. Reutiliza registro e consumidores dos artifacts 16015359633,16003330039,16021416851 já vinculados na ficha. Reprodução: workflow alexsmobs-230-differential e coletor --old-consumer-output / --interoperability-followup-output.

AMArmorMaterial class SHA c20bb5998f183acca4ead6699ec20c9d5d10da0468aa472454854d2535f67baa; ctor Code 8d2971a9563cd878f7c578a44511a32b3948a3d6d8458787378d060a2098a802; getDefenseForType Code b5eff3d2956124628fb7b13ff97688386252b666d943cfc17b2f4488fbc2a610 indexa array por ordinal; holder Code 5eec426e32866aee1e164840f71d01fdff266405fdc6c7dd4d1ce336cb0d3578. ItemModArmor class SHA 83ed22e327084287a415ee10478c4e77eaa92be400002dd784a36659af4db6bd, ctor Code efaa50886e939ab516b91f6b31a441191d56b6fe47f9aae2ee8a66ff8748a331 @0–24 usa holder e Type.getDurability(scalar), não AMArmorMaterial.getDurabilityForType. getDefaultAttributeModifiers Code ecc022e65acf77af02f9e993436c2b7f995bff84f113cd972816c20ec006bced @60–64 delega ArmorItem para CENTIPEDE/ROADRUNNER; MOOSE usa builder Code 167209d56e486b9ace389842c884ab64646a49f11d59e7db1046c542e3f83f18 @0–82,220–252. Valores finais de atributo/aceitação dependem de host, efeitos externos e estado; não inferir configuração implantada.

A prova fecha o comportamento original; dispatch efetivo, custo físico, valores modificados externamente e compatibilidade com futuras perks permanecem QA/N3. Não declarar hook seguro.
