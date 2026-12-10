# Endergrade

**Estado:** ⚠️ PARTIAL — raiz funcional independente observada, contrato N2 ainda não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:endergrade` @253–264 bootstrap208; EntityEndergrade SHA-256 `1dae42222bd4bebcb9e5cab8744dbdbc76343d6ae0ae3a47e99e1ef87451730b`.

## Montaria e cura de infecção

mobInteract(Player,InteractionHand)InteractionResult Code `5c751b15bbdab8d3a06de3346a1f1a70436dcd9657ddf910ba016935591434ff`: SADDLE e !saddled → shrink1 salvo creative, setSaddled(true), SUCCESS; não há gate baby explícito. Item tag ENDERGRADE_BREEDABLES e efeito ENDER_FLU → shrink1 salvo creative, heal8, removeEffect(ENDER_FLU) bool ignorado, SUCCESS. Não inferir remoção garantida nem cura de outros efeitos. Depois Animal.mobInteract; resultado !=SUCCESS, !isFood, !shift e saddled → player.startRiding(self), descarta bool, SUCCESS. Não equiparar SUCCESS a mount aceito.

getControllingPassenger Code `0386ed55249c10f237807f1acfb187fe140459bd4cdd8fb480a6fc6dbdbe93e2`: primeiro Player na lista com item ENDERGRADE_FOLLOWS em uma mão; sem esse item retorna null. Sem custo por tick nesse método. getRiddenInput Code `02ea16ca012114ede1531fa2b5d568397a31904313dbdda26f41259dbbad2233`: zza!=0 → sprint=true; lookAngle, para zza<0 yRot(π) (não muda Y), retorna (xxa,look.y*.3499999940395355,zza); zza==0 → sprint=false/ZERO, mesmo xxa!=0. getRiddenSpeed Code `3353903064321d9751ae98198539b233448aecb7808143f8d2c3acb422ab989b`: float(MOVEMENT_SPEED efetivo) * (onGround?.2f:.8f). tickRidden Code `6f8527fb12a97381b10958b5a48c98e3c811494847bcad319caea0fed6a8e49d`: super; zza!=0 ou xxa!=0 → rot(player.yaw,player.pitch*.25), copia yaw, seta maxUpStep, para navegação, limpa target, sprint=true. bite()V Code `afba2d5803f6dd431cfba2f5de59438e409e33ebc28cd07428dc376b3a9d08d5` só seta BITE_TICK=5; não prova dano.

Fronteira host montagem já documentada em Crocodile; falta tag publicada de ambos os itens, atributos, travel/gravidade pertinentes, NBT de saddle e controle de montaria. Cura por interação não duplica ficha do efeito. Pontos observáveis: consumo de saddle/alimento, efeito, gates de controle, input e velocidade.

## Evidência, fronteiras e pendências

CI [48456100814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48456100814) SUCCESS no HEAD `e8838d0ec170e315e3ad1b144489b44d059e0172`; artifact 16359387618 ZIP SHA-256 `25cf3757100b83483e5c9a9870145a0181d0fcab6d94615421bc13db99151846`, interoperability-followup.json SHA-256 `0c557b48f8df78b7913b52df9f31db14d5c8b4c078d7889a0a408920ab07004c`. ZIP/JSON recalculados e digest Actions confrontado; fingerprint publisher confere. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD indicado, bounded_candidate_triage e registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

### Complemento SHA-exato: controle e estado
bakeAttributes @3–34: HP20, armor0, ataque2 e speed 0.15000000596046448d (bases). Tags publicadas replace=false: endergrade_breedables=chorus_fruit (SHA-256 de4d1117a59ba6b9c099e54fff250dc45c043ae3644c2a41c843a601d953baeb), endergrade_follows=alexsmobs:chorus_on_a_stick (07560490c2d87c475ff26e70e3e6a664ec96e00c99de47780d50b1ce22621792); foodstuffs=chorus_fruit/chorus_flower, distinta da tag de cura. NBT addAdditionalSaveData @6–12 escreve Saddled por isSaddled; read @7–12 usa AMCompat.getBoolean/setSaddled. Falta fronteira travel/gravidade herdada e overrides concretos. Não garantir mount aceito nem deslocamento final apenas a partir do input.

CI [48460960612](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48460960612) SUCCESS no HEAD `c2deab053bcce1e7aefcecb1682da7dbba935bf5`; [artifact 16360952963](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48460960612/artifacts/16360952963), ZIP SHA-256 `1bc005c311f6885d8ce437f8ec4b55bb4a9900fbe2f5b59eef8c4d0bec584368`, interoperability-followup.json SHA-256 `dda9aab50bee6b7769076c13e06185e2bb5ebeba3cd09fc3fbe66294ede6b681`. ZIP/JSON recalculados e digest Actions/fingerprint publisher 2.1.13 conferidos. Reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado; grupos six_native_root_boundaries, six_root_callers, resources.
