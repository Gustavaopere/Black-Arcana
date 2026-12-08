# Rain Frog

**Estado:** ⚠️ PARTIAL — alteração climática exata; produtor da dança a fechar.

## Identidade e versão

Alex's Mobs Continued 2.1.13, NeoForge 1.21.1. `alexsmobs:rain_frog`: AMEntityRegistry.<clinit> Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7 @1681–1692 bootstrap #292. EntityRainFrog SHA 511f2b5ee552b4a4721159b1d3c0ca1214955d0fbf7edc0d0f40cdb16ff28ab0.

## Comportamento, targeting, parâmetros, custos e persistência

tick()V Code 1c24006eb2a10f25e302ae0389f3654560edb601ba78f6daeb4e635e72e4b277: danceTime>0 desenterra e decrementa; restante==1, weatherCooldown<=0 e AMCompat.gameRule WEATHER_CYCLE → changeWeather. Cooldown decrementado no mesmo callback. Jukebox inválida (distância ao centro>15 ou bloco não jukebox) limpa jukeboxing, danceTime e posição. 
changeWeather()V Code 6e676206cf99b985202e56831fa4f365d0e1db0876c59814334bcb33f33e56bf: t=24000+1200*nextInt(10), 24000–34800 ticks em incrementos de 1200; modo=0 se chovendo, senão nextInt(1)+1=1. Somente ServerLevel recebe setWeatherParameters(t,0,false,false) se modo0 ou (0,t,true,modo==2) caso contrário; modo2 não alcançável pela seleção observada. Define weatherCooldown=t+24000 (48000–58800 antes do decremento do tick) inclusive se level não ServerLevel. Escopo do pedido é o nível, não área radial nem ataque a entidade. Nenhum custo de mana/HP/item próprio em changeWeather. save/read (469f8a4ab8ffd81fff672e5e3f8ed4cf33b8e5088bde99eeccb784753407ef32 / dfd84f4e844ee50666ab62baef432c083584258fab797f881fe63c206e08675d) persistem Disturbed, Variant, WeatherCooldown; danceTime não salvo nesses métodos. Falta produtor da dança (inclusive duração inicial e gatilho), gamerule helper, vínculo de factory. Provider conserva autoridade; alteração de mundo exige política adequada de eventual integração, sem hook aprovado. Não afirmar clima final efetivo.

## Evidência e fronteira de validação

Publisher 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. [CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053), HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`; ambos recalculados. Grupos candidate_gameplay_roots e registry_census. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Modlist do sibling main `d1de8f878c48240b12764cde34a7679d51fa5cbc` indica #21 2.1.13; fingerprint histórico físico 2.3.0 não equivale a inspeção atual. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`.
