# Froststalker Helmet

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:froststalker_helmet`.
- Registro binário: AMItemRegistry.<clinit> @2010–2021; factory $98.
- Classes/declaracões relevantes: Registro de item confirmado; consumidores de pacificação ainda não isolados..

## Comportamento e escopo

Dossiê §6.4: pacificação relacionada a Froststalker. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver predicado de alvo, exceções e entidade elegível. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Predicados de liderança e targeting

Factory `$98` Code `c015fc5ac3569d5ce10194d9f0231bf574405077566f6cc9477b263183179b73` vincula o equipamento ao tipo HELMET. `EntityFroststalker.isValidLeader(LivingEntity)Z` Code `57182c3f66dd7f9a703dd174c4f2e4022b39869d7e0de4ddd9c4c39d7dfbd44b`: Player é recusado se lastHurtByMob não nulo e igual ao candidato; caso contrário testa item FROSTSTALKER_HELMET no HEAD. Não Player aceita apenas EntityFroststalker viva. `lambda$registerGoals$1` Code `c5b1269d806962759b073d0ecdf34c97676348e9c988e78b0ad351e7e1ece104` retorna !helmet no HEAD; `lambda$static$0(Player)` Code `02255b618ba07a5ee4e0e9eb070a9637b15b47ebcffbc30dce844a7680a0f7ef` retorna helmet. Não afirmar imunidade universal a ataque: faltam consumidores efetivos de ambos predicados/AI de liderança, material e condições de despachar targeting.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.

### Consumidores efetivos de liderança e alvo
EntityFroststalker.registerGoals Code `2530e7fd4a31206455277f689faed76fae8dfc58bd4ce0763a817cd0f483ddc7`: melee prioridade 2, follow prioridade 5; alvo HurtByTargetGoal prioridade 1 (alerta aliados), alvo tag FROSTSTALKER_TARGETS prioridade 2 intervalo 40, alvo Player prioridade 3 intervalo 80 e predicado !helmet. lookForPlayerLeader Code `f8e9e96256dfcaaf4f48a53e859f54c82314328c4a8c5fbcd2468c973a05b988`: quando líder não é Player, busca candidatos na AABB inflada 10, escolhe menor distância, troca liderança. startFollowing Code `7232975c9c1389d02eb52919f1ec309eaf3db2fe39e36b0419b136bd074490ef` armazena referência e incrementa follower count se Froststalker; stopFollowing Code `4c26eee2aaa39cbd76cd1479d5516b10478945037a182fb81ccd07acf56d4a57` remove a associação e zera referência. FroststalkerAIFollowLeader.canUse Code `e48e59557e1b80f3ce5063fde3f537f2bcbbec773f1ac3daa237a17178bde5d9`: recusa se tem seguidores; aceita se já seguidor; senão timer, busca Player na AABB inflada 60, menor distância e fallback para grupo Froststalker. nextStartTick Code `333f6e4a699ad4fcb717c73ad6cdaa25b9ef5da1ba8e05f30c34707793b49cd8`: 100+nextInt(200)%40 (100–139 avaliações). tick Code `0275629648324014d56b78a63898bb9fd75d14f218d0344df2001c9513a68945` solicita pathToLeader a cada 10 chamadas do goal. Melee canUse Code `be62be7cf5e61ed5954790e9423b56119be8d58077b987bf59845949ec9209f5`: alvo vivo válido como líder somente se lastHurtByMob igual ao alvo; se líder inválido aceita !fleeingFire. canContinueToUse Code `8ad2770da2529d2ce4e34d8c41e711dff2af9a603b3403956b0b1eac032b5312` exige alvo não nulo e não válido como líder. Receita 1 horn e 5 packed ice (SHA `ef008805dcce14d668c33b45c9a5e0fa05e74726e91a00fc09cdb5d6c5ab6295`). Material FROSTSTALKER: AMItemRegistry.<clinit> @419–458, fator durabilidade 9, defesa [3,3,3,3], encantabilidade 15, toughness 0.5, knockback 0. Restam corpo de pathToLeader/inRangeOfLeader e dispatch relevante; não presumir proteção universal. PARTIAL.

**Evidência complementar SHA-exata:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`; ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Ambos conferidos novamente. Publisher 2.1.13; host NeoForge 21.1.250; análise estática, NO_MUTATION.

## Fechamento N2 — evidência causal SHA-exata (07/12/2026)

Estados PARTIAL anteriores são históricos no escopo agora fechado. Não promover hook/QA.

- **identity:** alexsmobs:froststalker_helmet, AMItemRegistry.<clinit> @2010–2021 factory $98 c015fc5ac3569d5ce10194d9f0231bf574405077566f6cc9477b263183179b73, ItemModArmor FROSTSTALKER HELMET; slot HEAD.
- **behavior:** Predicados de liderança e goals conforme seções anteriores. isFollower()Z Code 71c0e2024b020b43b82e9fd486e7e643eb54e428a3ea778b7de388ad4c2a5148 requer leader !=null e isValidLeader; inRangeOfLeader Code 2255dc28dffcf0bb513b5e36a9768cc95677120ef588f0b8035f90a95b842ab1 distância<=60. Goal canContinueToUse Code 6f17390a515ee4553be85c1ea5b1ce2275231a4ea1012862f5d940dddd724e4a requer ambos; stop ab5860cb84cd2ab07291deec87d57015b5deac2e74ab0e8abb6feba441485556 chama stopFollowing.
- **parameters:** pathToLeader Code 0451198ca967fcb42e180ebaa9e4a577f809807fe784a0307301413dd62f147c: se follower, speed 1, Player 1.3, distância>24 do Player speed 1.399999976158142 e standFor(20); se distância>6 e navegação isDone pede moveTo(leader,speed). Timer/alcances anteriores preservados. Material fator 9, defesa [3,3,3,3], toughness 0.5, encantabilidade15, knockback0. ItemModArmor ctor efaa50886e939ab516b91f6b31a441191d56b6fe47f9aae2ee8a66ff8748a331 e host ArmorItem.Type.getDurability 64d873df9f8a7c9f229241c6d6a2f1951f528f249abf63c1d6ed7333e29d2ca7, HELMET base11 →99 durabilidade declarada; getDefenseForType b5eff3d2956124628fb7b13ff97688386252b666d943cfc17b2f4488fbc2a610 indexa ordinal, HEAD=3. buildAMModifiers 167209d56e486b9ace389842c884ab64646a49f11d59e7db1046c542e3f83f18 ADD_VALUE ARMOR +3, toughness +0.5.
- **targeting:** Player candidato usa helmet no HEAD; isValidLeader recusa candidato que é lastHurtByMob; predicado de busca não equivale a toda a validação de líder. Goal de alvo Player com !helmet e HurtByTargetGoal coexistem; não é imunidade a ataques, nem tame/owner persistente. Leader referência runtime e follower count, sem promessa de persistência.
- **costs:** Receita 1 froststalker_horn + 5 packed_ice →1 SHA ef008805dcce14d668c33b45c9a5e0fa05e74726e91a00fc09cdb5d6c5ab6295. Nenhum custo específico de pacificação, mana ou cooldown de uso; durabilidade de equipamento distinta da liderança.
- **integration:** Pontos observáveis: equipamento HEAD, predicados, escolha de liderança, targeting, intervalos de navegação e atributos. Não substituir AI do provider, não duplicar followers e não prometer proteção universal; NO_MUTATION.
- **validation:** CI 47918608043 em 9983081318997e2204aa4949ca704208eb137bb5, jobs 146975207595 e 146975206938 SUCCESS; artifact 16103377590 ZIP SHA-256 bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418, interoperability-followup.json SHA-256 89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b; artifact 16104243280 ZIP 0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce, host-followup.json SHA-256 85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394. ZIP e JSON recalculados. Reproduzir docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output no HEAD indicado; publisher 2.1.13 e host NeoForge 21.1.250 fixados. Evidências anteriores na ficha preservadas; instalação física atual e config efetiva não inferidas.

### Precisão do callback de atributos
Correção de dispatch: ItemModArmor.getDefaultAttributeModifiers Code ecc022e65acf77af02f9e993436c2b7f995bff84f113cd972816c20ec006bced não seleciona buildAMModifiers para FROSTSTALKER; delega ArmorItem.getDefaultAttributeModifiers. AMArmorMaterial.holder Code 5eec426e32866aee1e164840f71d01fdff266405fdc6c7dd4d1ce336cb0d3578 constrói ArmorMaterial com EnumMap por ordinal, encantabilidade, toughness e knockback; 3 defesa e 0.5 toughness são valores do material entregue ao host, não atribuir o dispatch ao buildAMModifiers. Sem alterar prova de liderança.
