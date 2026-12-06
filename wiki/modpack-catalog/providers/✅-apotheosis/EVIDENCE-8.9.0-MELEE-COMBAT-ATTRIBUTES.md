# Apotheosis 8.9.0 — conclusão dos atributos Melee

**Escopo:** 04/12/2026, base 6481d01ecfa3a7a862c874cec5234cbf89753f74 (#1349 integrado). Sete identidades históricas migradas: Graceful, Intricate, Lacerating, Lengthy, Murderous, Piercing, Violent. 13/13 atributos Melee atuais; 13/23 família Melee. JAR antigo recuperado por SHA-1, atual físico, AA 2.11.0, Placebo 9.9.4, MC 1.21.1/NeoForge 21.1.250/Java 21. Modlist registrada divergente (blob 333c985699cd54cf0a7b622ff4d531f144507d73). Reusar [produtor e nível](EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md), [dano auxiliar](EVIDENCE-8.9.0-MELEE-AUXILIARY-DAMAGE.md) e [proteção](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Igualdade de sete JSONs não é prova isolada de comportamento; consumidores físicos inspecionados. Sem nova identidade.

## Artefatos

| Artefato | SHA-1 | SHA-256 |
|---|---|---|
| Apotheosis-1.21.1-8.8.0.jar | 1e4837fcaf24fe73dba1082656736d872690b303 | 11848e1129595d1e9ac302679128364d2fedf2085d9539797c808a9929abf972 |
| Apotheosis-1.21.1-8.9.0.jar | 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 | 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e |
| ApothicAttributes-1.21.1-2.11.0.jar | 7ff0e452e10cb582c188626a413037e63db9ca04 | 17c42bb6dd5c0d820fe090e1bb5959578cd5ab7b70caf98a2a59b319fcc7e1ba |
| Placebo-1.21.1-9.9.4.jar | 007d52a42020a331d5272495f6d676e0ad1a2c13 | d8952c019d6e54befe37155bc9876985ec57bf73dd33872115c7a65ac6bceba0 |
| neoforge-21.1.250-client.jar | bab98816cfdbccc1e9076872771ef81f39afbcc9 | 01ba27020f208050884661ff393be3c392e02853d91825f9d5f1bb694282e83b |
| neoforge-21.1.250-universal.jar | 214c5293c8599b0aaadfdbfa92453ba23918a219 | 1f9cc68fe9ec0416475d34ce76e95a696b9721d5d338168563dab0632c3d2956 |
| client-1.21.1-20240808.144430-srg.jar | a4827225b3c07662ca68b03ea20d11433a0c0488 | a649bd3ce77f122d0f83ae1b37b4b303e662470f928b9bee5fbc76580805ffd4 |
| apothic_attributes.cfg | a3f6f93f2e18025b9273b8bcb7d901f92c1bed4e | 336a1dcfde783fb49e7f5ae3f5905179e2e7800c0cd41cee8fc6bd210edb2e06 |

## Delta de recursos e classes

| Membro | SHA-256 8.8.0 | SHA-256 8.9.0 |
|---|---|---|
| data/apotheosis/affixes/melee/attribute/graceful.json | 129141b840b6e44b751c39e6182157b49972db83a293eda8e5e5e6e9e009fa62 | 129141b840b6e44b751c39e6182157b49972db83a293eda8e5e5e6e9e009fa62 |
| data/apotheosis/affixes/melee/attribute/intricate.json | e0f8bba5118ba3558d57430e124577e7b646bb49cb4a56a63c6eaff89038d290 | e0f8bba5118ba3558d57430e124577e7b646bb49cb4a56a63c6eaff89038d290 |
| data/apotheosis/affixes/melee/attribute/lacerating.json | 5fdd39decfdfdf9ecb6ab5162af7afe7e5f433795219918268ab0d4ad890c771 | 5fdd39decfdfdf9ecb6ab5162af7afe7e5f433795219918268ab0d4ad890c771 |
| data/apotheosis/affixes/melee/attribute/lengthy.json | 3544e09b9b08c9c5fe01e60ade50f698ceff5a0e3eccbfb3f069e29b54dd3b71 | 3544e09b9b08c9c5fe01e60ade50f698ceff5a0e3eccbfb3f069e29b54dd3b71 |
| data/apotheosis/affixes/melee/attribute/murderous.json | af290dcbb57dc4969f754cdb0deb848bbc90205d5157ca9534423a54272c5f54 | af290dcbb57dc4969f754cdb0deb848bbc90205d5157ca9534423a54272c5f54 |
| data/apotheosis/affixes/melee/attribute/piercing.json | 18c56649522dca6624a85c4c077f7d734f35a40a290cd97d919e9357e60bdece | 18c56649522dca6624a85c4c077f7d734f35a40a290cd97d919e9357e60bdece |
| data/apotheosis/affixes/melee/attribute/violent.json | 25a8ab1e8e0e773e5f70bf77809ae58d6701a57e9651f83b064c715c84a72d22 | 25a8ab1e8e0e773e5f70bf77809ae58d6701a57e9651f83b064c715c84a72d22 |
| dev/shadowsoffire/apotheosis/affix/AttributeAffix.class | 73e2e2a28673fee188f1890d889a16a0151376eb531eeee2b985529e2ea49b7c | 73e2e2a28673fee188f1890d889a16a0151376eb531eeee2b985529e2ea49b7c |
| dev/shadowsoffire/apotheosis/affix/AffixInstance.class | e714a31e278877225d722ba4746e1d2bf441e0c64d6948b1c8c3a7a6bc22baf2 | e714a31e278877225d722ba4746e1d2bf441e0c64d6948b1c8c3a7a6bc22baf2 |
| dev/shadowsoffire/apotheosis/AdventureEvents.class | 0efa062837ee0c36fa1d43af11d18918d288f5cd4a53c7bf9fcdb04f055fbbc4 | 84868ffac4ba49da394351b87680964750d5e6ef5c0c6aadc88552871b4711c8 |
| dev/shadowsoffire/apotheosis/Apoth$LootCategories.class | 18156bc556fd455c09caa08ef521e43d9e072d084277c2181a1cb435e3d47545 | 17372d88e6fc8ec2f0faf42062f1e6eb49920aa78e75134c4b9adfc2fe666285 |

## Produtores, níveis e composição

Reusar cadeia AffixHelper.getAffixesImpl, AdventureEvents.affixModifiers -> AffixInstance.addModifiers -> AttributeAffix.addModifiers -> ModifierInst.build; categorias MAINHAND/HAND conforme JSON, identidade por grupo/suffix, filtro de categoria/raridade e seleção por peso positivo. AFFIXES/RARITY persistentes; L inicial nextFloat, persistido [0,2], Malice conforme dossiê. StepFunction float, N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01; sem clamp próprio em L=1. Tabelas históricas continuam aplicáveis. Host AttributeInstance.calculateValue (0–165) prova composição aditiva, multiplicadores base sobre d pós-aditivos e produto de totais, sanitizeValue ao fim. Não assumir que todo consumidor externo use esse atributo.

## Críticos — cadeia física e distinção de rotas

Reuso do mesmo hash AA 2.11.0 do dossiê auxiliar: AttributeEvents.apothCriticalStrike(LivingIncomingDamageEvent) HIGH (0–46) exige responsável LivingEntity, rejeita cannot_critically_strike. (47–78) lê C double, K float, RNG da vítima e D0. Loop (80–129) chama nextFloat antes de testar K>1; se RNG<=C e K>1, subtrai 1 de C, acrescenta D0*(K-1) ao acumulado, reduz K*=.85F. (129–190) se aumentou e atacante no servidor envia CritParticlePayload a jogadores rastreando chunk da vítima; setAmount ao fim. Sem criar novo DamageSource; outros listeners/mitigação podem alterar o resultado. C>=1 garante apenas a comparação de chance daquela iteração, não K>1 ou dano aceito; C=0 ainda compara inclusivamente. Afixo Intricate modifica C; Lacerating modifica K. Não confundir com flag crítica de AbstractArrow ou cooldown de cast. Giant Slaying excluído via tag stock; fogo/frio auxiliares podem receber crítico na chamada separada, conforme dossiê.

AA vanillaCritDmg(CriticalHitEvent) HIGH (0–31) lê CRIT_DAMAGE, modifica multiplicador com max apenas quando isVanillaCritical; não muda boolean isCriticalHit. CommonHooks.fireCriticalHit instancia e posta evento; CriticalHitEvent inicializa isCriticalHit e multiplier a partir dos valores vanilla e disableSweep=true. Player.attack (346–385) lê boolean final e aplica multiplier à parcela base, depois soma parcela de encantamento; outros listeners podem mudar o evento. Rota vanilla anterior a hurt, rota AA posterior no Incoming. Exemplo sem outros modificadores, D0=10,C=2,K=2: dois sucessos acrescentam 10*(2-1)+10*(1.7-1)=17, total 27; terceiro RNG zero com C=0 ainda poderia passar se K>1, por isso não declarar 27 garantido. A chance não é uma única rolagem percentual capada em 100%.

## Armadura — arquivo físico e consumidor

Configuração observada em config/apotheosis/apothic_attributes.cfg (hash acima), não execução comprovada:
    S:"Protection Formula"=1 - min(0.025 * protPoints, 0.85)
    S:"A-Value Formula"=if(damage < 20, 10, 10 + (damage - 20) / 2)
    S:"Armor Formula"=a / (a + armor)
    S:"Armor Toughness Formula"=min(toughness * 0.02, 0.6)
    S:"Negative Armor Factor"=0.015

ALConfig.load associa fórmulas às Optional Expression e Negative Armor Factor [0,1], padrão .015. ALCombatRules.getBypassResistance(D,A,T) usa expressão custom com variáveis damage, armor original, toughness e clamp [0,1]; fallback min(T*.02,.6). getAValue usa damage, fallback 10 se D<20, senão 10+(D-20)/2. getArmorDamageReduction(D,A2,T) usa variáveis a,damage,armor residual,toughness, sem clamp explícito de expressão; fallback a/(a+A2). getDamageAfterArmor (0–98) lê source.getEntity, apenas LivingEntity fornece shred/pierce, resistência computada antes das reduções. Shred e pierce só se magnitude>0.001F; aplica shred primeiro e pierce depois, ambos atenuados por (1-r). Para residual <=0 (98–114), amplifica D por fator negativo, sem rama de encantamento. Para positivo (115–188), calcula fração de dano tomado; source.getWeaponItem consulta directEntity.getWeaponItem ou null, não a mesma origem obrigatoriamente que source.getEntity. Em ServerLevel e arma não nula, modifica a efetividade (1-k) via EnchantmentHelper.modifyArmorEffectiveness, clamp [0,1], inverte para fração de dano. Host getDamageAfterArmorAbsorb chama CombatRules somente quando não BYPASSES_ARMOR; resistência, proteção e absorção seguem etapas próprias. Não atribuir alteração permanente de armadura, ignorar todo dano, ou usar como fórmula de PROT_PIERCE. Custom datapacks, expressões carregadas e mixins concorrentes não testados.

## Consumidores individuais

- **[graceful](affixes/melee/attribute/graceful.md)** — ATTACK_SPEED ADD_MULTIPLIED_TOTAL, melee_weapon/trident MAINHAND, base registro/jogador 4, [0,1024], sync. Multiplica o valor composto pelo fator 1+m, não soma m ataques por segundo. Player.getCurrentItemAttackStrengthDelay=20/S em ticks (float final); getAttackStrengthScale(offset)=clamp((ticker+offset)/delay,0,1), ataque usa .5F. Player.tick incrementa ticker e o host pode resetá-lo; attack reseta no fim do caminho normal. Dano base escalado por .2+.8*h*h, bônus de encantamento por h. h>.9 participa dos gates sprint/crítico/sweep; AA trackAttackStrength também usa .5 e dano auxiliar exige h>=.55. Exemplo S=2, m=.5 isolado -> S=3, atraso 6.667 ticks; não garante frequência real nem altera cooldown genérico de habilidade, animação de Epic Fight ou dano base. S=0 resulta atraso infinito pela divisão float/double.

- **[intricate](affixes/melee/attribute/intricate.md)** — CRIT_CHANCE ADD_VALUE, base .05, [0,10], sync; melee_weapon/trident MAINHAND, bow HAND. No callback AA apothCriticalStrike HIGH, source.getEntity LivingEntity (responsável, não direct entity), lê C e K vivos; rejeita tag cannot_critically_strike. RNG da vítima nextFloat<=C e K>1 para cada iteração; C-=1, bônus D0*(K-1), K*=.85F, até falha. Overcrit possível acima de 1, sem cap artificial de 100%; comparação inclusiva pode aceitar float zero mesmo C=0, não garantir chance nula matemática. D0 é o valor do evento na entrada deste listener; bônus aditivos, não multiplicativos entre iterações. Não muda CriticalHitEvent vanilla nem congela stats no disparo; projétil pode consumir atributo atual do responsável. Sem proc novo de cura ou dano independente.

- **[lacerating](affixes/melee/attribute/lacerating.md)** — CRIT_DAMAGE ADD_VALUE, base 1.5, [1,100], sync; melee_weapon/trident MAINHAND, bow HAND. K efetivo, não dano plano. Compartilha consumidor de Intricate: para N iterações bem-sucedidas, D=D0*(1+sum(K_i-1)), K_i=K*.85^i, com gates chance e K_i>1. Exemplo D0=10,C=2,K=2: dois sucessos nominais dão 27 HP solicitados, não 34; tentativa seguinte C=0 tem a ressalva de RNG zero. AA vanillaCritDmg(CriticalHitEvent) HIGH usa max(multiplicador atual,K) somente isVanillaCritical; não seta isCriticalHit. Player.attack posta evento com multiplicador inicial 1.5 se vanilla crítico, 1 caso contrário; se isCriticalHit final, multiplica apenas componente base já escalado e bônus Item antes de somar parcela de encantamento escalada. Incoming crítico AA atua depois, sobre valor do evento, sujeito a tags. Não presumir multiplicador único universal nem independência dos dois caminhos.

- **[lengthy](affixes/melee/attribute/lengthy.md)** — ENTITY_INTERACTION_RANGE ADD_VALUE, base 3, [0,64], sync; melee_weapon/trident MAINHAND, blocos de alcance. Player.entityInteractionRange lê valor vivo. canInteractWithEntity(Entity,double) rejeita removed, delega overload AABB; este testa distância quadrática olho à caixa estritamente <(R+d)^2. ServerGamePacketListenerImpl.handleInteract assegura thread, resolve alvo no ServerLevel, world border, AABB com d=1 e dispatch. Handler onAttack rejeita ItemEntity, ExperienceOrb, self, AbstractArrow não atacável, testa item habilitado e chama ServerPlayer.attack. Cliente GameRenderer.pick usa max(R_block,R_entity) para raycast, encurta ao bloco encontrado e seleciona hit de entidade mais próximo, filterHitResult testa alcance próprio sem tolerância do servidor; não é bypass de oclusão no cliente. Não altera BLOCK_INTERACTION_RANGE, raio sweep, voo de projétil ou alcance universal de magia; outros mods podem ter validações próprias.

- **[murderous](affixes/melee/attribute/murderous.md)** — ATTACK_DAMAGE ADD_MULTIPLIED_BASE, base de registro 2, jogador 1, faixa [0,2048]; melee_weapon/trident MAINHAND, Rare–Mythic. AttributeInstance.calculateValue: d=base+sum(ADD_VALUE); e=d+sum(d*m_base); total=e*product(1+m_total), sanitizeValue. Murderous aplica m*d sobre base pós-aditivos, não só base de registro; pode combinar com Violent (sem exclusão stock). Exemplo d=10 e m=.3, sem outros multiplicadores: 13; com Violent +4, 18.2. Player.attack lê ATTACK_DAMAGE exceto isAutoSpinAttack usa autoSpinAttackDmg, getEnchantedDamage-Dbase, escala base por .2+.8*h² e bônus encantado por h, depois Item.getAttackDamageBonus, CriticalHitEvent e soma bônus encantado, hurt. ServerPlayer.getEnchantedDamage delega EnchantmentHelper.modifyDamage com arma atual; base Player retorna D inalterado. Mob.doHurtTarget lê atributo, aplica EnchantmentHelper.modifyDamage em ServerLevel, fonte mobAttack e hurt. Sem novo dano, tipo, alvo ou garantia de dano final; não generalizar a outros mods.

- **[piercing](affixes/melee/attribute/piercing.md)** — ARMOR_PIERCE ADD_VALUE, base 0, [0,1000], sync; melee_weapon/trident MAINHAND, bow HAND. Host LivingEntity.getDamageAfterArmorAbsorb pula esta rota se BYPASSES_ARMOR; caso contrário CombatRulesMixin overwrite getDamageAfterAbsorb(LivingEntity,float,DamageSource,float,float) delega ALCombatRules.getDamageAfterArmor. Responsável source.getEntity LivingEntity, valores atuais de ARMOR_SHRED e ARMOR_PIERCE. Calcula resistencia r=getBypassResistance(D,A,T) sobre armadura original antes das reduções. S>.001F -> A1=A*(1-S*(1-r)); P>.001F -> A2=A1-P*(1-r); sem cada gate, mantém valor anterior. Com fórmulas default e arquivo instalado r=min(.02*T,.6); A2<=0 retorna D*(1+.015*(-A2)) e não chama modificador de efetividade de encantamento. A2>0 calcula k=a/(a+A2), a=10 se D<20, senão 10+(D-20)/2; se source.getWeaponItem !=null e vítima em ServerLevel, e=clamp(modifyArmorEffectiveness(...,1-k),0,1), k=1-e; retorna D*k. Config custom pode alterar a, k, r, fator negativo; r custom clampa [0,1], k custom não tem clamp próprio antes do ramo de encantamento. Não altera atributo de armadura persistentemente, não é PROT_PIERCE nem encantamento Piercing. Exemplo D=10,A=20,T=10,S=.25,P=5 -> r=.2,A2=12,D_after=100/22=4.545 HP (sem encantamento de efetividade), antes de resistência/proteção/absorção.

- **[violent](affixes/melee/attribute/violent.md)** — ATTACK_DAMAGE ADD_VALUE, base registro 2, jogador 1, faixa [0,2048]; melee_weapon/trident MAINHAND. Soma m na etapa d=base+sum(ADD_VALUE), depois multiplicadores base e total e sanitização. Não há exclusão stock com Murderous; o ganho final pode exceder m devido aos outros multiplicadores. Consumidores Player.attack e Mob.doHurtTarget e escala de força demonstrados no mesmo dossiê; autoSpinAttackDmg substitui a leitura de ATTACK_DAMAGE no ramo de giro do Player. Não garante m HP adicionais finais, não modifica automaticamente projétil/magia, não cria novo tipo de dano ou proc.

## Evidências reproduzíveis

| Artefato | Membro | SHA-256 |
|---|---|---|
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/AdventureEvents.class | 84868ffac4ba49da394351b87680964750d5e6ef5c0c6aadc88552871b4711c8 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/AttributeAffix.class | 73e2e2a28673fee188f1890d889a16a0151376eb531eeee2b985529e2ea49b7c |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/AffixInstance.class | e714a31e278877225d722ba4746e1d2bf441e0c64d6948b1c8c3a7a6bc22baf2 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/Apoth$LootCategories.class | 17372d88e6fc8ec2f0faf42062f1e6eb49920aa78e75134c4b9adfc2fe666285 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$Attributes.class | 9ae7ecd5454d1fb4e92619e39766b71aed37f4a39984f29e6ea36a2352ba03d8 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.class | 5ebb4273ed9297716790b82bc542cc6d9a97765168ad91110f75ad7801405738 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALCombatRules.class | e47331bdea31b733d001573a9da6505418d11f8035e51856f53508f673463fa4 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/ALConfig.class | dc05c3b45af09f0bf86e3157039c40a6b1f507882582a0f03e4084174f502a61 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/mixin/CombatRulesMixin.class | da01741d691bbff7db96ef3e78af13d8c9768853336ef5fd6fa329b6d48abcd0 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/ApothicAttributes.class | 8cbdb120ded469d6eec26b706d16cf5a360695239ed176a846672352b7351820 |
| Placebo-1.21.1-9.9.4.jar | dev/shadowsoffire/placebo/util/StepFunction.class | 63f4461328c9b39ae1636e7b5a847150a3e8e0b716867f8401a1a25f76419bae |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/player/Player.class | 277a886c7267e82baa4378282e3c892f16338c0a6a779f1cf361a0af7d7b09fd |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/LivingEntity.class | 52130dfb8dc4b5c48ec1ef12bf19b40ff29f6e38fc25b02b94202553f75ce5f4 |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/Mob.class | d1595b3090248ca3999579b3c6e1ff2554a99e7814a61654c976ba01cde5994d |
| neoforge-21.1.250-client.jar | net/minecraft/server/level/ServerPlayer.class | ec7c90a8b6a771cfd53b5038f377a72314b9efbf2301ed1ce540723b7d19c6d2 |
| neoforge-21.1.250-client.jar | net/minecraft/server/network/ServerGamePacketListenerImpl.class | f8193992da15902eadb8a77681b1d9ee4ab3bed175ab7029d46061fa6486ba15 |
| neoforge-21.1.250-client.jar | net/minecraft/server/network/ServerGamePacketListenerImpl$1.class | c5100bb362eb99d354d2f82df021e05734493a49fdbe6ba8d04caab0c55d0565 |
| neoforge-21.1.250-client.jar | net/minecraft/client/renderer/GameRenderer.class | 8940d76e3858fc3be78ea20c04921c66fc74827674e92280f45cee5d8f5c2d77 |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/ai/attributes/Attributes.class | efb890ebb672cf92ae5c6eceaf33af530de1278c8cb1afb8f3bb9a62e756eefa |
| client-1.21.1-20240808.144430-srg.jar | net/minecraft/world/entity/ai/attributes/AttributeInstance.class | 734e75edbc569c72565a92e05653ae126fe554f4872faf72c0916463bef399ba |
| neoforge-21.1.250-client.jar | net/minecraft/world/damagesource/DamageSource.class | 6fed4e35eed364877b7cb4601045235d06f29c738b58a616b0bb98520b5f660f |
| neoforge-21.1.250-client.jar | net/minecraft/world/item/enchantment/EnchantmentHelper.class | b5da85025991eb5d1c0cd361c1d76a12756768506236e571c2e0a3b550a771bb |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/CommonHooks.class | 86c8a56c77fff474bf4fe90f0354ad32698f018b5e19dc52a2725ee5ff96c73e |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/event/entity/player/CriticalHitEvent.class | 8cc98f4cfcd304937d085f63bb4b597259e2a5ce6b564a32e05af74118dc3a19 |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/event/entity/living/LivingIncomingDamageEvent.class | 0f13dcd0307f561141a4f1883c1cad2d345efbad52953396a50ef8baba626d87 |
| ApothicAttributes-1.21.1-2.11.0.jar | data/apothic_attributes/tags/damage_type/cannot_critically_strike.json | 0c1ed63560707796377711290c3290c86dc1e087b258ec57b5423c746787b5e3 |

Reprodução: hashes dos arquivos/membros; zipfile.read/json.loads; javap -p -c nas classes/métodos citados e -v -p em AttributeEvents para prioridade HIGH. Host classpath patch client, universal, SRG. Sem novo cast, projétil, área, owner ou custo de mana/cooldown próprio em qualquer dos sete atributos; efeito passivo enquanto equipamento elegível, custos nativos preservados. Contrato estático, não homologação de hook, testes físicos, compatibilidade de outros mods ou execução de mixins. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
