# Lava Vision

**✅ Contrato técnico estático certificado — publisher primário 2.1.13.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:lava_vision`; AMEffectRegistry.<clinit> @44–55; factory $1; `com.github.alexthe666.alexsmobs.effect.EffectLavaVision`, classfile SHA-256 `307f364c180db57a1d426e3abcf93ccab2704f8c93622c182e1e4ff85c9e22e1`.

## Comportamento, parâmetros, targeting e produtores

BENEFICIAL, tick próprio no-op. ClientEvents.onFogDensity: efeito + FogType.LAVA, near −8, far 50, cancela evento. onGetFluidRenderType LAVA/FLOWING_LAVA: translucent e handled=true. doWorldLastFrame !shadersCompat alterna renderer, guarda/restaura anterior e atualiza chunks nas transições. Poções 3600/9600 ticks amp0: LAVA_BOTTLE+BONE_SERPENT_TOOTH; extensão REDSTONE.

## Lacuna histórica (2.3.0; superada no recorte primário abaixo)

Fechar renderer e dispatch cliente; não é resistência a fogo, imunidade ou alteração física de fluido. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE_PERK_READY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Contrato causal N2 — publisher 2.1.13

Publisher primário 2.1.13: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Minecraft 1.21.1, NeoForge. Modlist documentada; não afirmar fingerprint físico atual. Preservar prova 2.3.0 como histórica.

### identity

AMEffectRegistry SHA-256 caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1, <clinit> @44–55, factory $1; EffectLavaVision SHA-256 307f364c180db57a1d426e3abcf93ccab2704f8c93622c182e1e4ff85c9e22e1. BENEFICIAL, cor 16738816; applyEffectTick retorna true sem mutação, shouldApplyEffectTickThisTick duration>0.

### behavior

ClientEvents SHA-256 f54d164f81f7e1e2ff91e1d90167635f4a6a50f0b143a5f2d1bd09ad7e5c4587. onRenderWorldLastEvent Code 93ce6656f2f061bf9bc48574bc9e37d3ebc9d815597279b52d297e256ac261bc chama doWorldLastFrame somente em AFTER_SKY. doWorldLastFrame Code c1ba9a2ffdec2315a8991746d6b3033440848f74aa861732ebc732eac98401c0 @0–130: se !shadersCompat e transição false→true, guarda renderer anterior e instala LavaVisionFluidRenderer; true→false restaura somente se referência anterior não nula; ambas transições marcam chunks e atualizam previousLavaVision. updateAllChunks Code 029ebaf7b6ef5c9b4e1ea79f376e46c590499084a6d1917c6d22f98250b87e73, viewArea não nula, itera sections e chama setDirty(false). ClientProxy.clientInit Code b9a741e4d60f02774877fcf4e53f366c75b39499f5cc0fe1638abd87d90215fb @0–10 registra ClientEvents no NeoForge.EVENT_BUS.

### parameters

onFogDensity Code a5535a070e8ad26fb42a357cf6064c6620e7bbe0d6ffd236419dfa1b8e0599e4 @0–55, near=-8, far=50, cancel=true; sem dependência de amplifier. LavaVisionFluidRenderer SHA-256 b377b4d745dc6dc10f2ce2de199f75e3bd630399f522ee4e18dc34cb7640e34c, tesselate Code 1ad12e217c0680bed5f88426f0f510ef5fd6e8d2d467b98cb7e94379c93c7d11 (1195/1195 instruções): ramo FluidTags.LAVA, usa sprites e tint do host, RGB dividido por 255, AMConfig.lavaOpacity convertido a float @36–40; @1272 e demais chamadas vertexVanilla propagam alpha; vertexVanilla Code d70ff37902ac13cfd5d0d5d7c093c62baa7260daad4d66a77ebd5ffe6aba6c12 aplica setColor(R,G,B,A), UV e light. Outros fluidos delegados ao super @2281–2289; Exception capturada @2295. CommonConfig ctor Code d755b2b14f83001d4d4dd78fb8f9a313898d8915daaa1e568a42e530846e4cf8 @28–59: lavaVisionOpacity default 0.65, limites declarados 0.01..1, shadersCompat default false. AMConfig.<clinit> @799–810: lavaOpacity inicial 0.6499999761581421, shadersCompat false; bake @0–33 copia configuração. Não confundir valor default com ativo no pack.

### targeting

LocalPlayer.hasEffect; névoa só FogType.LAVA; onGetFluidRenderType Code d6ca227f29402571b4e093bc2abe4bb162f3292b4d1a03627128aca201f626c6 @26–61 exige fluidos exatos Fluids.LAVA ou FLOWING_LAVA, então RenderType.translucent e handled=true. Renderer usa tag FluidTags.LAVA, distinção de conjunto de alvos. Nenhum dano, cura, alteração física de fluido ou imunidade demonstrado; distância da névoa não é alcance de cast.

### costs

AMEffectRegistry <clinit> @398–426 registra Potion lava_vision e long_lava_vision; factory $22 Code a702c128d76a61210314d54825d1d007dd1a8516b6d2040bd2975bd49b383e01 3600 ticks, $23 Code 48a048129e8de4c54a74238a5fc5ee45f77c7a43d15b89e07c84c38fc1519d86 9600 ticks, overload (Holder,I), amp0. registerBrewingRecipes0 Code a623cdb03fbf485290c4f8aa1219f164fe02e3f948d7030bfc3bd28f4b8a6e8e @116–169 LAVA_BOTTLE + BONE_SERPENT_TOOTH → LAVA_VISION_POTION; @172–205 poção + REDSTONE → LONG_LAVA_VISION_POTION. Custo declarativo de ingrediente, execução/consumo de brewing e poção pelo host; não mana nem custo por tick.

### integration

Separar status do portador, fog, substituição client-side e recurso de poção. previousFluidRenderer e previousLavaVision pertencem ao ClientEvents, não ao MobEffectInstance; não presumir restauração durante alterações concorrentes de shaders/config. Contrato estático de chamadas e parâmetros, não garantia de postagem/aceitação do evento Citadel embutido, renderer instalado ou compatibilidade de GPU/mods. Sem hook mutador homologado, NO_MUTATION.

### Validação

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.
