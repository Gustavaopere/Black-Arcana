# Spiked Turtle Shell

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade, comportamento e escopo

Registro alexsmobs:spiked_turtle_shell, AMItemRegistry.<clinit> @1366. ServerEvents.onLivingUpdate @292–345: Player com item exato em HEAD, não isEyeInFluid(FluidTags.WATER), solicita MobEffects.WATER_BREATHING por 310 ticks, amp0, flags false,false,true; descarta bool de addEffect. Não há débito por tick demonstrado. Receita HHH/HCH, 5 spiked_scute + turtle_helmet →1; SHA-256 53294da7898adc09551b1db6b87f910d0dd43bdfe3ce0b72588966ef81041980. Necessário fechar factory/material e censo de outros consumidores do equipamento (possível efeito distinto ainda não comprovado); não presumir retaliação pelo nome.

## Evidência

Artifact 16003330039, CI 47685366215/job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6. ServerEvents class SHA-256 4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634, onLivingUpdate(Lnet/minecraft/world/entity/LivingEntity;)V Code 293b65fb2b1451ce836cfc32df767e70570585669da95b6659f52efa36536207, 446 instruções retidas integralmente.

CI [47958176159](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47958176159), SUCCESS no HEAD c8f39c78911596980193cb7613661e11af091e64; artifact 16122608189, ZIP SHA-256 24816380e75dab51e3859ab8f9959170af95eddd25bde85cf00ca2f24bd31c42, interoperability-followup.json SHA-256 58bb2313840424cf05f6dbe55acd652557460fbcf60f93e2cf9ad67cbe770cc8; host 16123428326, ZIP SHA-256 603ae9fe7aa55c39d1e483a425f00da0a24deb8786f694d2171716d2a437460f, host-followup.json SHA-256 d900775a8de16c2c13f7b7cb256972d7a2b7bd08a559e04e9a196f385e1cb917. ZIP e JSON recalculados; publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8, host NeoForge 21.1.250. Reprodução --interoperability-followup-output / --host-followup-output.

Artifact 11202548934, CI 36949047824 SUCCESS, ZIP SHA-256 e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d; javap-all-item-bytecode.txt SHA-256 16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07; recipes-json.txt SHA-256 311985e03f41e5d5c2b3a01629f2d09c25e32f88c9e245bca355a64e3.

Publisher 2.1.13; modlist #21 reconfirmada no sibling main ecd06822eb24521b58282b789912d890b7cf9605. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED; universo aberto.


## Fechamento N2 — comportamento nativo e fronteiras exatas

Estados PARTIAL anteriores são históricos; QA e hook independentes.

- **identity:** alexsmobs:spiked_turtle_shell, AMItemRegistry.<clinit> @1366–1377, factory $52 ItemModArmor(SPIKED_TURTLE_SHELL_ARMOR_MATERIAL,HELMET) demonstrada pelo javap do artifact 11202548934 (hashes na ficha).
- **behavior:** Além da respiração, ServerEvents.onLivingDamageEvent(LivingIncomingDamageEvent)V Code bf6c9480377e4598381948b289a9c51137394f995af9bc34d2303926849c92c1 @80–99 exige source.getEntity LivingEntity, @229–276 vítima Player (cancela e retorna se Mimic Octopus do próprio dono), @277–372 se HEAD exato e distância < soma larguras+0.5, solicita hurt(thorns(wearer),1) no agressor, ignora retorno, depois knockback(0.5,sin((attackerYaw+180)*0.017453292),-cos(...)). AMCompat.knockback Code 7b8dd6676afa9a727331adcd560e768b2fb3ec27f61ea4a417653a3e7cb594c4 delega LivingEntity.knockback(DDD). Não há teste de amount>0 nesse ramo (gate anterior de Soulsteal é independente). Não garante retaliação aceita, nem ausência de recursão/eventos externos.
- **parameters:** Water Breathing 310 ticks amp0, flags false,false,true quando olho fora da tag WATER. Dano de espinhos solicitado1, knockback strength0.5, threshold soma larguras+0.5 estrito. AMItemRegistry.<clinit> @253–293 define material fator35, defesas [3,3,3,3], enchantability30, toughness1, knockbackResistance0.2f. ItemModArmor.<init> Code efaa50886e939ab516b91f6b31a441191d56b6fe47f9aae2ee8a66ff8748a331 usa holder e Type.getDurability(fator); defesa HEAD3 nominal; não inferir atributos após modificadores.
- **targeting:** Player portador; respiração no próprio wearer; retaliação ao LivingEntity de DamageSource.getEntity (não necessariamente projétil direto), distância e gate de dono acima. Censo de consumidores SPIKED_TURTLE_SHELL inclui registry, dois métodos ServerEvents e AMModelLayers/CustomArmorRenderProperties (render), sem outro efeito material demonstrado.
- **costs:** 5 spiked scute + turtle helmet →1; material reparável com spiked scute (javap AMItemRegistry configuração material @154–178); nenhum débito de durabilidade direto nesses dois callbacks, durabilidade base do HELMET×35; desgaste normal host separado.
- **integration:** Observar duração de buff, dano incoming, identidade HEAD, threshold, source thorns e knockback. Não reemitir dano nem status; NO_MUTATION.
- **validation:** CI [47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053) SUCCESS no HEAD ffed02f00b3e8591e4f05ff3dce6bc245c1ff690. Artifact 16124658983 ZIP SHA-256 390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05, interoperability-followup.json SHA-256 2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4; host artifact 16123709821 ZIP 7adb442bae2adf0265a5489fd587fac0a64d968faec7efe092bfc60a7f2ccd0b, host-followup.json SHA-256 06db7ed7d8ce2b754ca72e3dc8ccea45c2d371af711fff32cf5a01ea471c72c1. ZIP/JSON hashes recalculados; publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8; NeoForge 21.1.250. Reprodução --interoperability-followup-output / --host-followup-output no HEAD citado; evidências anteriores preservadas.
