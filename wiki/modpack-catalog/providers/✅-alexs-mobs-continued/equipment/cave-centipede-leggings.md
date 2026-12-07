# Cave Centipede Leggings

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:centipede_leggings`.
- Registro binário: AMItemRegistry.<clinit> @1086–1097; factory $32.
- Classes/declaracões relevantes: Registro de item confirmado; classe da factory e consumidor ainda não projetados..

## Comportamento e escopo

Dossiê §6.4: escalada de paredes. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver verificação de equipamento, movimento, colisão, estados e lado. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.


## Complemento SHA-exato — consumidor de equipamento

Reutilização de old-consumers.json (artifact 16003330039, CI 47685366215/job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, JSON SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, recalculados), publisher 2.1.13. ServerEvents class SHA-256 4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634, onLivingUpdate(Lnet/minecraft/world/entity/LivingEntity;)V, 446/446 instruções retidas, instruction_sha256 5a182fbd1dbc07d760785969e0a7aede7b8777cb475bc62429e8f009c2ab63fd (digest da projeção de instruções, não Code cru). Reproduzir --old-consumer-output.

onLivingUpdate @505–621, portador LivingEntity com item exato CENTIPEDE_LEGGINGS no slot LEGS, horizontalCollision=true, !isInWater(). Zera fallDistance; lê v atual; vy=0.1d salvo shift ou (bloco de apoio NÃO scaffolding E isSuppressingSlidingDownLadder()), quando vy=0. Escreve vx=clamp(vx,−0.15000000596046448,0.15000000596046448), vz idem e vy calculado. Sem leitura de nível de encantamento, sem alteração de alvo externo, sem dano ou débito próprio nessa janela; frequência depende do despacho de onLivingUpdate. Não há guarda de lado nessa janela; não presumir chamada exclusiva de servidor. Registry bootstrap127 liga lambda$static$32()Item; receita data/alexsmobs/recipe/centipede_leggings.json SHA-256 85b627bffb19162df7e34db56d351ecc51111c662b3789ee616a84dd00804dec (conteúdo ainda não obtido). Pendências: factory e comportamento de armadura material/atributos e despacho efetivo do callback. Escalada special já comprovada; manter PARTIAL até delimitar restantes relevantes.

Sem novo certificado neste complemento. NO_MUTATION.

### Vínculo da factory

AMItemRegistry `$32` Code `8953050e66cc95315842c71cc96f41c1f66781fbf5da8f46e9171cafcab8327a` instancia ItemModArmor com material CENTIPEDE e tipo LEGGINGS. Vincula o equipamento do consumidor de escalada já registrado ao material nativo. Restam material/atributos e dispatch host; não presumir dano ou velocidade a partir de nome.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.

## Fechamento N2 — evidência complementar SHA-exata

Os estados PARTIAL das seções anteriores são históricos e superados neste escopo. 

- **identity:** Registro alexsmobs:centipede_leggings; factory $32 Code 8953050e66cc95315842c71cc96f41c1f66781fbf5da8f46e9171cafcab8327a; ItemModArmor CENTIPEDE, LEGGINGS.
- **behavior:** ServerEvents.onLivingUpdate(LivingEntity)V @505–621: exact LEGS, horizontalCollision, !isInWater; fallDistance=0, clamp X/Z e atribuição Y.
- **parameters:** vy=0.1 salvo shift ou (apoio não scaffolding e isSuppressingSlidingDownLadder), quando 0; X/Z clamp ±0.15000000596046448. Material: scalar 20, defesa [6,6,6,6], enchantability 22, toughness 0.5, knockbackResistance 0; registro @81–124.
- **targeting:** Portador LivingEntity, somente movimento próprio; não seleciona alvo externo. Sem guarda explícita de lado no ramo.
- **costs:** Receita shaped SSS/S S/S S (7 centipede_leg), 1 resultado; SHA 85b627bffb19162df7e34db56d351ecc51111c662b3789ee616a84dd00804dec. Durabilidade Type.LEGGINGS.getDurability(20); sem débito por escalada, mana ou cooldown no ramo.
- **integration:** Equipamento e colisão são condições; ponto observável antes do clamp/setDeltaMovement e reset fallDistance; manter proprietário e autoridade nativa. NO_MUTATION; hook/dispatch NOT_VERIFIED; QA NOT_TESTED.
- **validation:** CI 47890804971/jobs 146880210628 (native) e 146880211227 (host), SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, ZIP SHA-256 3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26, interoperability-followup.json SHA-256 dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7; host 16090294334 ZIP SHA-256 b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745, host-followup.json SHA-256 5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0, NeoForge 21.1.250. Hashes recalculados. Reutiliza registro e consumidores dos artifacts 16015359633,16003330039,16021416851 já vinculados na ficha. Reprodução: workflow alexsmobs-230-differential e coletor --old-consumer-output / --interoperability-followup-output.

AMArmorMaterial class SHA c20bb5998f183acca4ead6699ec20c9d5d10da0468aa472454854d2535f67baa; ctor Code 8d2971a9563cd878f7c578a44511a32b3948a3d6d8458787378d060a2098a802; getDefenseForType Code b5eff3d2956124628fb7b13ff97688386252b666d943cfc17b2f4488fbc2a610 indexa array por ordinal; holder Code 5eec426e32866aee1e164840f71d01fdff266405fdc6c7dd4d1ce336cb0d3578. ItemModArmor class SHA 83ed22e327084287a415ee10478c4e77eaa92be400002dd784a36659af4db6bd, ctor Code efaa50886e939ab516b91f6b31a441191d56b6fe47f9aae2ee8a66ff8748a331 @0–24 usa holder e Type.getDurability(scalar), não AMArmorMaterial.getDurabilityForType. getDefaultAttributeModifiers Code ecc022e65acf77af02f9e993436c2b7f995bff84f113cd972816c20ec006bced @60–64 delega ArmorItem para CENTIPEDE/ROADRUNNER; MOOSE usa builder Code 167209d56e486b9ace389842c884ab64646a49f11d59e7db1046c542e3f83f18 @0–82,220–252. Valores finais de atributo/aceitação dependem de host, efeitos externos e estado; não inferir configuração implantada.

A prova fecha o comportamento original; dispatch efetivo, custo físico, valores modificados externamente e compatibilidade com futuras perks permanecem QA/N3. Não declarar hook seguro.
