# Rain Frog

**Estado:** ⚠️ PARTIAL — alteração climática exata; produtor da dança a fechar.

## Identidade e versão

Alex's Mobs Continued 2.1.13, NeoForge 1.21.1. `alexsmobs:rain_frog`: AMEntityRegistry.<clinit> Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7 @1681–1692 bootstrap #292. EntityRainFrog SHA 511f2b5ee552b4a4721159b1d3c0ca1214955d0fbf7edc0d0f40cdb16ff28ab0.

## Comportamento, targeting, parâmetros, custos e persistência

tick()V Code 1c24006eb2a10f25e302ae0389f3654560edb601ba78f6daeb4e635e72e4b277: danceTime>0 desenterra e decrementa; restante==1, weatherCooldown<=0 e AMCompat.gameRule WEATHER_CYCLE → changeWeather. Cooldown decrementado no mesmo callback. Jukebox inválida (distância ao centro>15 ou bloco não jukebox) limpa jukeboxing, danceTime e posição.
changeWeather()V Code 6e676206cf99b985202e56831fa4f365d0e1db0876c59814334bcb33f33e56bf: t=24000+1200*nextInt(10), 24000–34800 ticks em incrementos de 1200; modo=0 se chovendo, senão nextInt(1)+1=1. Somente ServerLevel recebe setWeatherParameters(t,0,false,false) se modo0 ou (0,t,true,modo==2) caso contrário; modo2 não alcançável pela seleção observada. Define weatherCooldown=t+24000 (48000–58800 antes do decremento do tick) inclusive se level não ServerLevel. Escopo do pedido é o nível, não área radial nem ataque a entidade. Nenhum custo de mana/HP/item próprio em changeWeather. save/read (469f8a4ab8ffd81fff672e5e3f8ed4cf33b8e5088bde99eeccb784753407ef32 / dfd84f4e844ee50666ab62baef432c083584258fab797f881fe63c206e08675d) persistem Disturbed, Variant, WeatherCooldown; danceTime não salvo nesses métodos. Falta produtor da dança (inclusive duração inicial e gatilho), gamerule helper, vínculo de factory. Provider conserva autoridade; alteração de mundo exige política adequada de eventual integração, sem hook aprovado. Não afirmar clima final efetivo.

## Evidência e fronteira de validação

Publisher 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. [CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053), HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`; ambos recalculados. Grupos candidate_gameplay_roots e registry_census. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Modlist do sibling main `d1de8f878c48240b12764cde34a7679d51fa5cbc` indica #21 2.1.13; fingerprint histórico físico 2.3.0 não equivale a inspeção atual. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`.

## Complemento SHA-exato — 08/12/2026

setDancing(Z)V Code 852da2d02552c1dcdaac4703395b1ff620b1004fecbbc53b7c1f8d58b23a1e7a: true e weatherCooldown==0 → DANCE_TIME=240+nextInt(200), senão zero. setDanceTime(I)V 96d49871e55017ae4989cb165012d40cf2104857183669ec357a5ee3c5609d38 grava SynchedEntityData, defineSynchedData aab85205ebb8605528b75cc03c609569bab88ca4cee3f61f81f854e13347920c inicia zero. Construtor aa3148b7ee72722a3908a5befae0f287ad785c27ae02f817d3e437edcd4f7bf6 inicia weatherCooldown0. setRecordPlayingNearby fa16414cf0824eed355d906f900548a75c51964101439afa330bef0ef6b0024b envia MessageStartDancing(id,flag,BlockPos) ao servidor, seta jukeboxPos se flag senão null. AMCompat.gameRule 7e72dba01e3f3b93f348c43a7f393e479b7a4fba455ed48979e438977e530861 contém RULE_WEATHER_CYCLE @119–129. Falta handler/dispatch e vínculo do enum; PARTIAL.

**Validação:** CI 47973045177 SUCCESS em f855efaf5daa46dc718434d707e0dc36e65ebcbd; artifact 16128994328 ZIP SHA-256 db2c2e2e7c7aa8aa1c44e42e503477dfe525c5a0e095be374e4771cd62a1ed7e / interoperability-followup.json 05e84d3767c660ad809e7284fc25de4f91f83ce4561028a42e1ceb67f8538378; host 16129412078 ZIP 1f55714aa8a5e71ee453c99d8377b136ab0670d7d3a00c34a42e1d737b6609f7 / host-followup.json 3ea9889b02153465df1545d440f98e754274f0396ec31f050b624d211badbb1f. Hashes recalculados. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output no HEAD citado; publisher 2.1.13, host NeoForge 21.1.250; sem inspeção física atual.
