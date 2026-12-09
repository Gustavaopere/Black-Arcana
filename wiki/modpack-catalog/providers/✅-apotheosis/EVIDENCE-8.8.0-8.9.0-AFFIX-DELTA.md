# Apotheosis 8.8.0 -> 8.9.0 — delta físico dos afixos e lote de atributos de armadura

**Escopo e estado:** 04/12/2026, base Black-Arcana 5e13e8de43e8d48347de8ebf27153168cf6dbb62 (#1342 integrado). Artefato histórico obtido por consulta SHA-1 à API Modrinth, arquivo https://cdn.modrinth.com/data/rqFWfVlz/versions/nEWTeHFF/Apotheosis-1.21.1-8.8.0.jar ; SHA-1 coincide com a modlist histórica. Não se afirma que esse arquivo seja uma cópia de backup local, somente que a identidade SHA-1 registrada corresponde. A versão física atual no diretório Mods continua 8.9.0; AA 2.11.0 / Placebo 9.9.4; NeoForge 21.1.250 / MC 1.21.1 / JDK 21. A modlist registrada permanece 8.8.0 (blob 333c985699cd54cf0a7b622ff4d531f144507d73); não foi alterada. [Base física e cinco novos afixos](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md).

## Artefatos exatos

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

## Delta de identidades e recursos

94 -> 99 afixos stock; 94 identidades anteriores mantidas, 93 JSONs semanticamente iguais (parse JSON, comparação de objetos, não igualdade de bytes), 1 alterado (Timekeeping adiciona shield), cinco novos, nenhum removido. Classes na árvore affix: 90 antigas, 91 atuais, 87 binariamente iguais; alteradas AffixHelper, AffixHelper.ClientAccess, AffixRegistry; novo AttributeToggleAffix. Árvores loot: 42/42 classes binariamente iguais. Identidade de recursos/classes não prova sozinha identidade de dependências ou consumidores. Nenhuma nova identidade nesta sessão; recorte histórico + novos permanece 168. Os 13 certificados deste lote são migrações de fichas existentes, não novos objetos; os demais contratos históricos permanecem válidos para a 8.8.0. Não se generaliza para os demais 81 afixos históricos.

### Recursos (SHA-256 dos bytes do membro)

| ID relativo a apotheosis: | Delta | SHA-256 8.8.0 | SHA-256 8.9.0 |
|---|---|---|---|
| armor/attribute/adamantine | igual (JSON) | f42aecfb5be823b1149765c82b61f00c1b8797ba1f36563f50c2f22f324cad8b | f42aecfb5be823b1149765c82b61f00c1b8797ba1f36563f50c2f22f324cad8b |
| armor/attribute/aquatic | igual (JSON) | d3eb007b1d92a44855578dfca6dbe7ee98def374294775f883af432bd9862ada | d3eb007b1d92a44855578dfca6dbe7ee98def374294775f883af432bd9862ada |
| armor/attribute/blessed | igual (JSON) | 7922f4258703964f22eb46007b24fe31dd1135d3bd521c2cf02ae257ad48357c | 7922f4258703964f22eb46007b24fe31dd1135d3bd521c2cf02ae257ad48357c |
| armor/attribute/elastic | igual (JSON) | 6d4dd518b2bde2a20b672750b6e8b2dbf5c65c362704f1ca04650518b27ce706 | 6d4dd518b2bde2a20b672750b6e8b2dbf5c65c362704f1ca04650518b27ce706 |
| armor/attribute/fireproof | igual (JSON) | 6ec968c8b40d12cb4fb6bcd433db446cce30111893baa9be974f91097e9f9201 | 6ec968c8b40d12cb4fb6bcd433db446cce30111893baa9be974f91097e9f9201 |
| armor/attribute/fortunate | igual (JSON) | 4f71c51b5315cdd2f179bc3424f7422d39da3ab52c573a0b50335a4766c69335 | 4f71c51b5315cdd2f179bc3424f7422d39da3ab52c573a0b50335a4766c69335 |
| armor/attribute/gravitational | igual (JSON) | cb15e897fd3857703b7563ec591efb13afa97b45b2e6ddafb9ffab704c29a35d | cb15e897fd3857703b7563ec591efb13afa97b45b2e6ddafb9ffab704c29a35d |
| armor/attribute/ironforged | igual (JSON) | 030c4b6e686d6cc48e54d52ec286e904761037450f2538f83a5d16d8a13c9e60 | 030c4b6e686d6cc48e54d52ec286e904761037450f2538f83a5d16d8a13c9e60 |
| armor/attribute/oxygenated | igual (JSON) | 863db4dfdfca6a7321d1603f55b26bc90dfa3cf43fe72e8d9e8a2d726c3960fb | 863db4dfdfca6a7321d1603f55b26bc90dfa3cf43fe72e8d9e8a2d726c3960fb |
| armor/attribute/spiritual | igual (JSON) | 411de9c987e0b987161a27aba944e6293e5a67eeec2e248652f6491562216091 | 411de9c987e0b987161a27aba944e6293e5a67eeec2e248652f6491562216091 |
| armor/attribute/stalwart | igual (JSON) | c1efa9cefa5bf71e86960595cabc1864b0477456b952ad373996be3441f7ba35 | c1efa9cefa5bf71e86960595cabc1864b0477456b952ad373996be3441f7ba35 |
| armor/attribute/steel_touched | igual (JSON) | b1553a528a9f48e0d6f6ef737cedf6a0f967525875022ef7c983c518e2d894be | b1553a528a9f48e0d6f6ef737cedf6a0f967525875022ef7c983c518e2d894be |
| armor/attribute/timekeeping | alterado | 7ca149ef57417b2989d316bc5758bb8cacc9004384e740ffba13aa69639c963f | 6e0983f9a05f08f6528bbc3d874921eadba2af9c417b562674cd203897d29691 |
| armor/attribute/unbound | igual (JSON) | 7ed9a36a07cade0b411a748352583e0cf23930f78dfa4c7e47a877612321af63 | 7ed9a36a07cade0b411a748352583e0cf23930f78dfa4c7e47a877612321af63 |
| armor/attribute/windswept | igual (JSON) | c0ae1c829ec4cd633366c78b429c9b082847cf70e23a79110e5467eeaa398fda | c0ae1c829ec4cd633366c78b429c9b082847cf70e23a79110e5467eeaa398fda |
| armor/attribute/winged | igual (JSON) | cc44f59a4ca45e8d3e3b13e76188b533eeed3faf62dfb522338bf3c3e22f54da | cc44f59a4ca45e8d3e3b13e76188b533eeed3faf62dfb522338bf3c3e22f54da |
| armor/dmg_reduction/blast_forged | igual (JSON) | 1cd6119273762531c92464f58dcf5ea51b193d565a1d03b1084b44be61ac9dca | 1cd6119273762531c92464f58dcf5ea51b193d565a1d03b1084b44be61ac9dca |
| armor/dmg_reduction/blockading | igual (JSON) | 3adb57d999b85b2cd766033dbf53f14b7eaf4c78bdebe6514fa4898c9229f3cc | 3adb57d999b85b2cd766033dbf53f14b7eaf4c78bdebe6514fa4898c9229f3cc |
| armor/dmg_reduction/deflective | igual (JSON) | 533f722971c6b37007b0e09fc16dbeb843e2b2b3e5f0b9c42bd6f243aeb34678 | 533f722971c6b37007b0e09fc16dbeb843e2b2b3e5f0b9c42bd6f243aeb34678 |
| armor/dmg_reduction/feathery | igual (JSON) | a3397155780915a7841b310a180e4f97cf9b65fd2d0974b56eba490adb4f3533 | a3397155780915a7841b310a180e4f97cf9b65fd2d0974b56eba490adb4f3533 |
| armor/dmg_reduction/grounded | igual (JSON) | 779d526c74033aa5dc91ed83314f92e3c243177e86c553293d8ace0712894af3 | 779d526c74033aa5dc91ed83314f92e3c243177e86c553293d8ace0712894af3 |
| armor/dmg_reduction/runed | igual (JSON) | 0d43e5196eccf121288a4f42c27fd0d0a27427a6250fb80eea16578f2796b94b | 0d43e5196eccf121288a4f42c27fd0d0a27427a6250fb80eea16578f2796b94b |
| armor/mob_effect/blinding | igual (JSON) | b64ac58e05b0388d9a9bbb7e2632c9086cd2b7c1d6fd41dd32b0b7138e99a6ea | b64ac58e05b0388d9a9bbb7e2632c9086cd2b7c1d6fd41dd32b0b7138e99a6ea |
| armor/mob_effect/bolstering | igual (JSON) | b65c694204994048dc399f5b4bd84e7f0913c3979f74fce6ec3b04b4ed95d4c3 | b65c694204994048dc399f5b4bd84e7f0913c3979f74fce6ec3b04b4ed95d4c3 |
| armor/mob_effect/bursting | igual (JSON) | 4ef2bbe96b53b267f5726cbdc6a7e8bed656c7aeca593f50a7de7b1609f6ba01 | 4ef2bbe96b53b267f5726cbdc6a7e8bed656c7aeca593f50a7de7b1609f6ba01 |
| armor/mob_effect/nimble | igual (JSON) | 974e17528182e1151adc8508a55a018d420fe7ba859a95a95e3f8a8436a052ee | 974e17528182e1151adc8508a55a018d420fe7ba859a95a95e3f8a8436a052ee |
| armor/mob_effect/revitalizing | igual (JSON) | 9c6681c7cc18d1141b5c2704a14d1f9e133ca7aa8bde6411c276f4c8035a0643 | 9c6681c7cc18d1141b5c2704a14d1f9e133ca7aa8bde6411c276f4c8035a0643 |
| boots/ability/steadfast | novo | - | b5a58394b73f4b276f0446ea6c65f2430c09489749edf22e57995dc7a22cc8d1 |
| boots/ability/surefooted | novo | - | 68d6c06b152a9b0afbdabd5fbb4949de02769f18a77290375e5ce867bea51d14 |
| boots/ability/unhurried | novo | - | 3e5e4088991e59527366844c8ea9c95b4af833111340ab12ce16e4b65e322473 |
| breaker/ability/enlightened | igual (JSON) | 1087ef1fd07bd1835148735cb1c6ffa45385a2f57997a41f749c7ddc2aba0df2 | 1087ef1fd07bd1835148735cb1c6ffa45385a2f57997a41f749c7ddc2aba0df2 |
| breaker/ability/sandforming | igual (JSON) | 62543e123ddd8909bc17bcb32eefe7760f4eff7e77325f627f4701b5d885292a | 62543e123ddd8909bc17bcb32eefe7760f4eff7e77325f627f4701b5d885292a |
| breaker/ability/stoneforming | igual (JSON) | d112cbd543f1602050a0ec313b3bbb0d3512d2dde6cac28a203a2f9db75ad9c7 | d112cbd543f1602050a0ec313b3bbb0d3512d2dde6cac28a203a2f9db75ad9c7 |
| breaker/ability/supermassive | igual (JSON) | 1012f5c50d34b5239d208a28dd88bf5363b3e7758d96372aaa8f9242179aa28b | 1012f5c50d34b5239d208a28dd88bf5363b3e7758d96372aaa8f9242179aa28b |
| breaker/attribute/destructive | igual (JSON) | 4908eafb201a1fdf7f994d4ae682a197f81db7f34419388ccd8975c1ec0e75a3 | 4908eafb201a1fdf7f994d4ae682a197f81db7f34419388ccd8975c1ec0e75a3 |
| breaker/attribute/experienced | igual (JSON) | ce5adaac2e91351442478f425ca609b721252fde442af71e0702d400c35a1627 | ce5adaac2e91351442478f425ca609b721252fde442af71e0702d400c35a1627 |
| breaker/attribute/lengthy | igual (JSON) | 8780825fbfd1ccf54b5dd549293964e9c9e60db915347597554e5d7b950010d5 | 8780825fbfd1ccf54b5dd549293964e9c9e60db915347597554e5d7b950010d5 |
| breaker/attribute/submerged | igual (JSON) | 405026cb8bdf0034231a4f2fb119cec29c6a30de930c57bbe5accdd3450cc3f3 | 405026cb8bdf0034231a4f2fb119cec29c6a30de930c57bbe5accdd3450cc3f3 |
| breaker/effect/omnetic | igual (JSON) | 88093ea6a6ec5f13ae95b9ddb039ddc8667c8780bd407a0dc71d5a1397e030f4 | 88093ea6a6ec5f13ae95b9ddb039ddc8667c8780bd407a0dc71d5a1397e030f4 |
| breaker/effect/radial | igual (JSON) | ac2d5858269f3b69c8ad0810ae44909eb2b9a237bf2ba3da6d0bf358cb4afb3b | ac2d5858269f3b69c8ad0810ae44909eb2b9a237bf2ba3da6d0bf358cb4afb3b |
| breaker/enchantment/prosperous | igual (JSON) | 05153b26889f192ec7076f81df58ad7240920e66d3d6cd462537bd04e3c75b5e | 05153b26889f192ec7076f81df58ad7240920e66d3d6cd462537bd04e3c75b5e |
| breaker/mob_effect/spelunkers | igual (JSON) | bed4eb486ba8b028c644c58bfc17e83cd4d4f309291d25cfc2a3c34609beec20 | bed4eb486ba8b028c644c58bfc17e83cd4d4f309291d25cfc2a3c34609beec20 |
| breaker/mob_effect/swift | igual (JSON) | b57c5d504baf9470280866ba58febf34c123ee6632f06a0651a6efb73d3ff545 | b57c5d504baf9470280866ba58febf34c123ee6632f06a0651a6efb73d3ff545 |
| generic/attribute/lucky | igual (JSON) | dfc7722009806673206d21c73e910312b04060101d31223a7e6ce048ba01ad66 | dfc7722009806673206d21c73e910312b04060101d31223a7e6ce048ba01ad66 |
| generic/telepathic | igual (JSON) | a8fae1a8b4e3c52369cf3ca9dcba2c48433f116817bd75d8ec3a5fc057d2d470 | a8fae1a8b4e3c52369cf3ca9dcba2c48433f116817bd75d8ec3a5fc057d2d470 |
| melee/attribute/berserking | igual (JSON) | 17d4824df7d4b85079e74d388f565e7eae1e22ee473085d0a08b5a37495234a7 | 17d4824df7d4b85079e74d388f565e7eae1e22ee473085d0a08b5a37495234a7 |
| melee/attribute/forceful | igual (JSON) | 7ce59a2024d027fa730767b6cb400c02fa30cb5253d29f7dddad6504e453754c | 7ce59a2024d027fa730767b6cb400c02fa30cb5253d29f7dddad6504e453754c |
| melee/attribute/giant_slaying | igual (JSON) | d1521fdb6cbdf12ab6ca06ab46bff527824cdec4c5310cc9fd4a9ae5f2734918 | d1521fdb6cbdf12ab6ca06ab46bff527824cdec4c5310cc9fd4a9ae5f2734918 |
| melee/attribute/glacial | igual (JSON) | f067ff94348e84d1aea4b672bd05d333348325ba07b907825f81208642cc59b0 | f067ff94348e84d1aea4b672bd05d333348325ba07b907825f81208642cc59b0 |
| melee/attribute/graceful | igual (JSON) | 129141b840b6e44b751c39e6182157b49972db83a293eda8e5e5e6e9e009fa62 | 129141b840b6e44b751c39e6182157b49972db83a293eda8e5e5e6e9e009fa62 |
| melee/attribute/infernal | igual (JSON) | 75fadcbc14398a5853d2075d6bf4f60b7537029caff46caf0ed4f237cbda058a | 75fadcbc14398a5853d2075d6bf4f60b7537029caff46caf0ed4f237cbda058a |
| melee/attribute/intricate | igual (JSON) | e0f8bba5118ba3558d57430e124577e7b646bb49cb4a56a63c6eaff89038d290 | e0f8bba5118ba3558d57430e124577e7b646bb49cb4a56a63c6eaff89038d290 |
| melee/attribute/lacerating | igual (JSON) | 5fdd39decfdfdf9ecb6ab5162af7afe7e5f433795219918268ab0d4ad890c771 | 5fdd39decfdfdf9ecb6ab5162af7afe7e5f433795219918268ab0d4ad890c771 |
| melee/attribute/lengthy | igual (JSON) | 3544e09b9b08c9c5fe01e60ade50f698ceff5a0e3eccbfb3f069e29b54dd3b71 | 3544e09b9b08c9c5fe01e60ade50f698ceff5a0e3eccbfb3f069e29b54dd3b71 |
| melee/attribute/murderous | igual (JSON) | af290dcbb57dc4969f754cdb0deb848bbc90205d5157ca9534423a54272c5f54 | af290dcbb57dc4969f754cdb0deb848bbc90205d5157ca9534423a54272c5f54 |
| melee/attribute/piercing | igual (JSON) | 18c56649522dca6624a85c4c077f7d734f35a40a290cd97d919e9357e60bdece | 18c56649522dca6624a85c4c077f7d734f35a40a290cd97d919e9357e60bdece |
| melee/attribute/vampiric | igual (JSON) | 4a9b78a583d840eb5e4341ed71d2d79d77f070368861b6a4499e3a189ba7a718 | 4a9b78a583d840eb5e4341ed71d2d79d77f070368861b6a4499e3a189ba7a718 |
| melee/attribute/violent | igual (JSON) | 25a8ab1e8e0e773e5f70bf77809ae58d6701a57e9651f83b064c715c84a72d22 | 25a8ab1e8e0e773e5f70bf77809ae58d6701a57e9651f83b064c715c84a72d22 |
| melee/cleaving | igual (JSON) | 4a0a546f9004f358ba8575a5d4ea8c9ed63fb0a0d731dc910786a65ea2c4157a | 4a0a546f9004f358ba8575a5d4ea8c9ed63fb0a0d731dc910786a65ea2c4157a |
| melee/executing | igual (JSON) | 82c6b304811b912ebb99969d2b1374fb884167cb101e6f0b441a83a4cb0d42ad | 82c6b304811b912ebb99969d2b1374fb884167cb101e6f0b441a83a4cb0d42ad |
| melee/festive | igual (JSON) | 1b58741c8bd4f7227b1aa2a08e6c8ba9364f4b5c1e03a7fdf844c759f2047a6b | 1b58741c8bd4f7227b1aa2a08e6c8ba9364f4b5c1e03a7fdf844c759f2047a6b |
| melee/mob_effect/bloodletting | igual (JSON) | 9165d7ca5454dc3f37ff8fb913c8b1aa4862b81209eeafd22e535f3353a31dfa | 9165d7ca5454dc3f37ff8fb913c8b1aa4862b81209eeafd22e535f3353a31dfa |
| melee/mob_effect/caustic | igual (JSON) | 6b7e220f3820b350ed291a6d6c5f94420a50e8d65b44c4e1896c2e9273f97449 | 6b7e220f3820b350ed291a6d6c5f94420a50e8d65b44c4e1896c2e9273f97449 |
| melee/mob_effect/elusive | igual (JSON) | addd19d1359f94d555b0374f83a6d5109d67b9301c2af3100896e2ad0ff53978 | addd19d1359f94d555b0374f83a6d5109d67b9301c2af3100896e2ad0ff53978 |
| melee/mob_effect/omniscient | igual (JSON) | 19410a3127f1e8d874e767bf837dee2f0c1faf428fca93e49594228a917ed61c | 19410a3127f1e8d874e767bf837dee2f0c1faf428fca93e49594228a917ed61c |
| melee/mob_effect/sophisticated | igual (JSON) | d94ab5c975d574ed526d582ee364e79459785a7afbdbff43344cbca099acde29 | d94ab5c975d574ed526d582ee364e79459785a7afbdbff43344cbca099acde29 |
| melee/mob_effect/weakening | igual (JSON) | 33e2cfa9b8185b009c1ef323658e9ff4ec7bc645fc409ac2adc83c4a594fec85 | 33e2cfa9b8185b009c1ef323658e9ff4ec7bc645fc409ac2adc83c4a594fec85 |
| melee/thunderstruck | igual (JSON) | a3e9a42078ba30f60f2e56188dc1b239774da08a0b670d28b43506042a012dff | a3e9a42078ba30f60f2e56188dc1b239774da08a0b670d28b43506042a012dff |
| ranged/attribute/agile | igual (JSON) | 7691a289340eaf8de52c8511e1b0f07f2a81313f41e71b8eb0a4b44cb1836a88 | 7691a289340eaf8de52c8511e1b0f07f2a81313f41e71b8eb0a4b44cb1836a88 |
| ranged/attribute/elven | igual (JSON) | bf49e501f6e256806887d611501af02f82dd8a973258e2126ca83219b5b2a7af | bf49e501f6e256806887d611501af02f82dd8a973258e2126ca83219b5b2a7af |
| ranged/attribute/streamlined | igual (JSON) | a9098aa1814b3340b56721ee3d7d6bbf49fb711d6c82502cc6c0dc7f18f0cb42 | a9098aa1814b3340b56721ee3d7d6bbf49fb711d6c82502cc6c0dc7f18f0cb42 |
| ranged/attribute/windswept | igual (JSON) | 2a122888fa3dd6f75f285b14d7cb0ee86c937f85368383b9f5c730f520fc0003 | 2a122888fa3dd6f75f285b14d7cb0ee86c937f85368383b9f5c730f520fc0003 |
| ranged/enchantment/prosperous | igual (JSON) | 1a0da1ae6015c880d83dc8901fcd87acdd378e4b39a86502e967655de910443b | 1a0da1ae6015c880d83dc8901fcd87acdd378e4b39a86502e967655de910443b |
| ranged/magical | igual (JSON) | a1b108941127abbc0b9509177127534f5eb6fbc1324cae41bd60f0ed6400e366 | a1b108941127abbc0b9509177127534f5eb6fbc1324cae41bd60f0ed6400e366 |
| ranged/mob_effect/acidic | igual (JSON) | ebbfc0e08d018fc3f1fe47e081c5c4ccc7b060c8d84530748d19cf63b9e1fec4 | ebbfc0e08d018fc3f1fe47e081c5c4ccc7b060c8d84530748d19cf63b9e1fec4 |
| ranged/mob_effect/blighted | igual (JSON) | e3f42d72551e981ebfb0610c64f17ada3611982d3b8115098e8918b84d6e4980 | e3f42d72551e981ebfb0610c64f17ada3611982d3b8115098e8918b84d6e4980 |
| ranged/mob_effect/deathbound | igual (JSON) | e68851d279ca07142000a192526dd8a2cbea5ac527c07dfc52140a11fcff6714 | e68851d279ca07142000a192526dd8a2cbea5ac527c07dfc52140a11fcff6714 |
| ranged/mob_effect/ensnaring | igual (JSON) | 0fb6f6a479a91ee0b78c1da313eca9ea164895a1245f12ce3540e87e5b2dfba4 | 0fb6f6a479a91ee0b78c1da313eca9ea164895a1245f12ce3540e87e5b2dfba4 |
| ranged/mob_effect/fleeting | igual (JSON) | cc06fc948d5e4f59720d0b3b8e4a2a2e165f97554fad74fac42dc184dba74671 | cc06fc948d5e4f59720d0b3b8e4a2a2e165f97554fad74fac42dc184dba74671 |
| ranged/mob_effect/grievous | igual (JSON) | bad38b615fb837573088ef6c94e9c2c44a49af2346dbae208dce14fe9a2c85d7 | bad38b615fb837573088ef6c94e9c2c44a49af2346dbae208dce14fe9a2c85d7 |
| ranged/mob_effect/ivy_laced | igual (JSON) | 8848bb07d39a1029f82de54ff02ae4daf366c92a7ca13be66cfbaf1424181d17 | 8848bb07d39a1029f82de54ff02ae4daf366c92a7ca13be66cfbaf1424181d17 |
| ranged/mob_effect/shulkers | igual (JSON) | e73e15780609fa88d39b5d62a2842e370a2522fe01e78d333d46be6f951018a8 | e73e15780609fa88d39b5d62a2842e370a2522fe01e78d333d46be6f951018a8 |
| ranged/spectral | igual (JSON) | bfc47963f47796f23e83bc1e85ce742c5fb4e9af718efc042617192d245f81d5 | bfc47963f47796f23e83bc1e85ce742c5fb4e9af718efc042617192d245f81d5 |
| shears/effect/gardening | igual (JSON) | ac65ebe00752e45d107606364d1b448e9585205ecc5ffce29ed4cf1cf73d705d | ac65ebe00752e45d107606364d1b448e9585205ecc5ffce29ed4cf1cf73d705d |
| shears/effect/leafforming | igual (JSON) | 39ca01d76e93e2b2f55f94003cf580dbef287b6509d58a5d43a6843c487b6386 | 39ca01d76e93e2b2f55f94003cf580dbef287b6509d58a5d43a6843c487b6386 |
| shield/attribute/ironforged | igual (JSON) | 1cbcd7c298ca65554c27b3fd583610a85816cc7b6563037d348a4c061b1b24ee | 1cbcd7c298ca65554c27b3fd583610a85816cc7b6563037d348a4c061b1b24ee |
| shield/attribute/stalwart | igual (JSON) | a6abb838e372ad0b962e1c7b81364a95bee374a2332ca8ec0af7c8303720dcf9 | a6abb838e372ad0b962e1c7b81364a95bee374a2332ca8ec0af7c8303720dcf9 |
| shield/attribute/steel_touched | igual (JSON) | 6a364ea45d297475e45020e0a32caffc2d017973dde426fc6ad66dabbc49fda2 | 6a364ea45d297475e45020e0a32caffc2d017973dde426fc6ad66dabbc49fda2 |
| shield/catalyzing | igual (JSON) | d646b4dad976b8712b3ba8cbed17a582e702a0ee987938813a7f0b71535df919 | d646b4dad976b8712b3ba8cbed17a582e702a0ee987938813a7f0b71535df919 |
| shield/mob_effect/devilish | igual (JSON) | 448dad0f21884c45b335db653ceefd75ad93025efcf91ea91ba919a2d645e39a | 448dad0f21884c45b335db653ceefd75ad93025efcf91ea91ba919a2d645e39a |
| shield/mob_effect/galvanizing | igual (JSON) | 2391bc93484e66a1bff35a6b98da65fb46e8a1630c621d5f0fc5537efbbb2ebe | 2391bc93484e66a1bff35a6b98da65fb46e8a1630c621d5f0fc5537efbbb2ebe |
| shield/mob_effect/reinforcing | igual (JSON) | 25f7604ab871959174e944e1283c8ab6204859c76471af7a9612705a28909ec1 | 25f7604ab871959174e944e1283c8ab6204859c76471af7a9612705a28909ec1 |
| shield/mob_effect/venomous | igual (JSON) | 12c996707a26658d564c444c6bef60807269dcd2624e942d17f7f48d11fc75fb | 12c996707a26658d564c444c6bef60807269dcd2624e942d17f7f48d11fc75fb |
| shield/mob_effect/withering | igual (JSON) | 55a60112262c8a94c3b0402b8857d991ab347b4711c57e818bb9e07924e606b8 | 55a60112262c8a94c3b0402b8857d991ab347b4711c57e818bb9e07924e606b8 |
| shield/psychic | igual (JSON) | 5aaaa39baaad74eb478e7468b2ba220a3a67c64941ed06c427daf3493326228b | 5aaaa39baaad74eb478e7468b2ba220a3a67c64941ed06c427daf3493326228b |
| shield/retreating | igual (JSON) | 952955e2685f89bd2ecbf20fc1cdaa1c74b9e7febf649de4baaec26caeb9cb78 | 952955e2685f89bd2ecbf20fc1cdaa1c74b9e7febf649de4baaec26caeb9cb78 |
| weapon/attribute/nullifying | novo | - | c31da261427a3f352c15105d5e62a11799610fa276b0b5efd7eec2f85565e1ee |
| weapon/attribute/runebreaking | novo | - | 1a48c64e2396f6faa43086dac2f56bcd93c7add93bf31c52232ac91e9a384bcc |
| weapon/attribute/shredding | igual (JSON) | 324f3584529d16caa0944e90f033168b5370e10dc3d7d46f314e228e2880a042 | 324f3584529d16caa0944e90f033168b5370e10dc3d7d46f314e228e2880a042 |

### Classes relevantes comparadas

| Classe | SHA-256 8.8.0 | SHA-256 8.9.0 |
|---|---|---|
| dev/shadowsoffire/apotheosis/affix/AffixHelper$ClientAccess.class | 5dd74cd0dd58888668298d2c7e9fabfecd128f94084ac3363b2523ff5e8722bb | c0b50fda8563230c8c3679cd70f42dad2250a4f38345c7dd1828b29cff81908d |
| dev/shadowsoffire/apotheosis/affix/AffixHelper.class | 443eb737fc7809bdc1ff6ec3494b9bac5232e388d4b1ddfd0e01af1a0f1aea03 | 81f571c2b9abafa2ad0aff7c54f97633bdde076cb786b84dd270779b9fdfb270 |
| dev/shadowsoffire/apotheosis/affix/AffixRegistry.class | 7363a91ce01821d06d9692da73705e67243573e7b2c2645b1bf3e907c7b85015 | a96b9176bf5e882e41c22abd247e471619d680ae17eee6ca9df49d17d87a9d16 |
| dev/shadowsoffire/apotheosis/affix/effect/AttributeToggleAffix.class | - | 7e3891d491b0fed72fade36a5fcc1b99449c1c56a2642c3e0da6058e58aa509f |
| dev/shadowsoffire/apotheosis/AdventureEvents.class | 0efa062837ee0c36fa1d43af11d18918d288f5cd4a53c7bf9fcdb04f055fbbc4 | 84868ffac4ba49da394351b87680964750d5e6ef5c0c6aadc88552871b4711c8 |
| dev/shadowsoffire/apotheosis/Apoth$LootCategories.class | 18156bc556fd455c09caa08ef521e43d9e072d084277c2181a1cb435e3d47545 | 17372d88e6fc8ec2f0faf42062f1e6eb49920aa78e75134c4b9adfc2fe666285 |
| dev/shadowsoffire/apotheosis/affix/Affix.class | 565f7193d2a7bd7a6f683a54ca96ea94155a6241d72ccc37daa147b18fbac7fb | 565f7193d2a7bd7a6f683a54ca96ea94155a6241d72ccc37daa147b18fbac7fb |
| dev/shadowsoffire/apotheosis/affix/AffixDefinition.class | cd38e1809a75b2a99455b2c9bb77808b469de31d3f343ddc7248ceeaabcdfc8b | cd38e1809a75b2a99455b2c9bb77808b469de31d3f343ddc7248ceeaabcdfc8b |
| dev/shadowsoffire/apotheosis/affix/AttributeAffix.class | 73e2e2a28673fee188f1890d889a16a0151376eb531eeee2b985529e2ea49b7c | 73e2e2a28673fee188f1890d889a16a0151376eb531eeee2b985529e2ea49b7c |
| dev/shadowsoffire/apotheosis/affix/AttributeAffix$ModifierInst.class | 274c9b2f3db71e90a3c8c1f9d4f4f34847dc966950864c4256df4be1d3b2a65e | 274c9b2f3db71e90a3c8c1f9d4f4f34847dc966950864c4256df4be1d3b2a65e |
| dev/shadowsoffire/apotheosis/affix/AffixInstance.class | e714a31e278877225d722ba4746e1d2bf441e0c64d6948b1c8c3a7a6bc22baf2 | e714a31e278877225d722ba4746e1d2bf441e0c64d6948b1c8c3a7a6bc22baf2 |
| dev/shadowsoffire/apotheosis/affix/ItemAffixes.class | 76e5aef4d9aa3ef2e05093bc1b11e206b18863899930922b21ed3ea58d80dcd0 | 76e5aef4d9aa3ef2e05093bc1b11e206b18863899930922b21ed3ea58d80dcd0 |
| dev/shadowsoffire/apotheosis/affix/ItemAffixes$Builder.class | 8d1cbdd173ac6e324fd17e09751a908971f081dc717bd39ad41ec897e9afbe26 | 8d1cbdd173ac6e324fd17e09751a908971f081dc717bd39ad41ec897e9afbe26 |
| dev/shadowsoffire/apotheosis/loot/LootController.class | d63c4df6d0548d2d6a6ce78f3a41e51b0351a2cd8bc80bfcb165d432a7968983 | d63c4df6d0548d2d6a6ce78f3a41e51b0351a2cd8bc80bfcb165d432a7968983 |
| dev/shadowsoffire/apotheosis/loot/LootRule$AffixLootRule.class | 818255d76fc589a4ed2c3294240ae79d13621f04293f6be84e4c154ce99670f2 | 818255d76fc589a4ed2c3294240ae79d13621f04293f6be84e4c154ce99670f2 |
| dev/shadowsoffire/apotheosis/tiers/TieredWeights.class | 89ceba54ed451aa566e12a90bcfd4f2f673bb7b4a2c99f3bfaf40de8c3346dd5 | 89ceba54ed451aa566e12a90bcfd4f2f673bb7b4a2c99f3bfaf40de8c3346dd5 |
| dev/shadowsoffire/apotheosis/tiers/TieredWeights$Weight.class | 6ae77c342f20fa62d4d10c8d4bac88023164911cd4bf2e67b41b714755889812 | 6ae77c342f20fa62d4d10c8d4bac88023164911cd4bf2e67b41b714755889812 |
| dev/shadowsoffire/apotheosis/tiers/GenContext.class | 2449dd4d8d8596462d8876a2aca9776498f9a973904a5ac9c593a516dbbebbec | 2449dd4d8d8596462d8876a2aca9776498f9a973904a5ac9c593a516dbbebbec |

## Produtor e dispatch compartilhados

AffixRegistry registra attribute e novo attribute_toggle; Affix, AffixDefinition, AttributeAffix, ModifierInst, AffixInstance, ItemAffixes, Builder, LootController e LootRule.AffixLootRule binariamente iguais nos artefatos; os métodos affixModifiers/lambda de AdventureEvents e getAffixes/getAffixesImpl/streamAffixes de AffixHelper foram confrontados com os corpos atuais e preservam o caminho material (não se afirma identidade da classe inteira). LootController seleciona tipo, elegibilidade e exclusões bilaterais; TieredWeights.Weight.getWeight retorna weight+Math.round(luck*quality); hasPositiveWeight exige resultado positivo. LootRule.AffixLootRule solicita nextFloat, Builder.upgrade ignora valor<=0 e, por bootstrap Float.max, conserva max do nível anterior e candidato limitado a [0,2], não soma nível; ItemAffixes.CODEC admite [0,2]. getAffixesImpl verifica holder, categoria/raridade e nível; AdventureEvents.affixModifiers -> AffixInstance.addModifiers -> AttributeAffix.addModifiers -> ModifierInst.build -> StepFunction.get(level), operação e ID de afixo/grupo, evento de stack. Placebo 9.9.4 já verificado no dossiê físico: N=round((max-min)/step), magnitude min+int(N*(L+0.5/N))*step em float. Afixo é passivo, portador do equipamento é alvo; sem cast, mana, cooldown próprio, projétil, AOE ou dano autônomo, salvo consumidor explicitado na ficha. Peso não é chance absoluta.

Apoth.LootCategories: HEAD/CHEST/LEGS/FEET por categoria; armorSlot rejeita carved pumpkin e BlockItem de AbstractSkullBlock, usa ItemStack.getEquipmentSlot e fallback Equipable.get, compara slot. SHIELD usa HAND. AA EquipmentSlotGroups.HAND inclui MAINHAND/OFFHAND; EquipmentSlotCompat converte para vanilla. AA AttributeEvents.stackAttrModifierCompat posta StackAttributeModifiersEvent, reconstrói grupos vanilla se alterados; builder rejeita atributo+ID repetidos, não afirmar soma garantida. Host AttributeInstance.calculateValue (0–165) no JAR SRG (ausente do patch JAR client) calcula X=base+soma ADD_VALUE, Y=X*(1+soma ADD_MULTIPLIED_BASE), Z=Y*produto(1+ADD_MULTIPLIED_TOTAL), depois sanitizeValue. Usar JAR patch client primeiro, universal para NeoForge, SRG para classes não presentes no patch. Os limites de registro são os valores declarados na base host, não garantia de ausência de alteração por modpacks/datapacks.

## Mudança compartilhada material: Malice

AffixHelper.getMaliceTargets exclui inválidos e level-independent; canApplyMalice exige >=2 elegíveis e não todos em L>=2. applyMalice usa seed apoth_reforge_seed do jogador em SingleThreadedRandomSource (8.8.0 usava XoroshiroRandomSource). Se apenas um alvo tem L<2, escolhe esse e, quando nextFloat<0.033, não seleciona segundo alvo; caso contrário sorteia outro diferente. Se mais de um alvo abaixo de 2, sorteia dois distintos da lista elegível (não somente abaixo de 2). Builder.upgrade(primeiro,2) por Float.max, put(segundo,0) se não nulo (0 permanece no mapa; valor negativo removeria). Persiste componente AFFIXES, incrementa TOUCHED_BY_MALICE, atualiza seed do jogador. Mudança relevante para origem e distribuição do nível, sem alterar a fórmula StepFunction. Este é o fechamento da fronteira de produtor de L para o lote, não certificação do item/estação de Malice e seus custos. As três novas habilidades de toggle independentes de L são excluídas do alvo de Malice. Não contar esse auxiliar como novo afixo.

## Consumidores comuns de armadura (AA 2.11.0)

ALCombatRules.getDamageAfterArmor (0–188) lê atributos vivos do responsável do DamageSource se LivingEntity. R=getBypassResistance(D,A,T), default min(0.02*T,0.6), expressão alternativa clamp [0,1]. Se s>0.001, A'=A*(1-s*(1-R)); se p>0.001, A''=A'-p*(1-R). A''<=0 retorna D+negativeArmorFactor*(-A'')*D; senão getArmorDamageReduction retorna default a/(a+A''), a=10 se D<20, senão 10+(D-20)/2. Se arma !=null e ServerLevel, EnchantmentHelper.modifyArmorEffectiveness recebe 1-fator, resultado clamp [0,1] e convertido novamente. Host getDamageAfterArmorAbsorb (0–37) chama hurtArmor e CombatRules.getDamageAfterAbsorb somente quando não BYPASSES_ARMOR; getArmorValue faz floor, toughness lido float. CombatRulesMixin delega ao ALCombatRules. Config física observada: A-Value, Armor, Armor Toughness Formula e Negative Armor Factor correspondem aos defaults descritos (0.015 para fator negativo); não se afirma estado efetivamente carregado. Resistência, proteção e absorção posteriores não fazem parte desse fator.

## Lote atual — treze fichas individuais

As tabelas históricas de magnitudes continuam aplicáveis onde o JSON atual é igual; Timekeeping mudou somente categorias (comparação estrutural). As fichas abaixo têm seção explícita 8.9.0 e preservam o texto histórico 8.8.0. Consumidores atuais foram lidos diretamente: não se presume que AA 2.10.1, cuja consulta por SHA-1 na API Modrinth retornou 404, seja igual à 2.11.0. O histórico permanece no Git e nas fichas.

- **[adamantine](affixes/armor/attribute/adamantine.md)** — Armadura efetiva (ADD_MULTIPLIED_BASE). Host Attributes.ARMOR declara base 0, faixa [0,30] na classe host antes de modificações externas. getArmorValue usa floor; getDamageAfterArmorAbsorb ignora a rota para BYPASSES_ARMOR, chama hurtArmor e CombatRules.getDamageAfterAbsorb com armadura inteira e toughness float. AA 2.11.0 substitui cálculo via ALCombatRules (fórmula compartilhada abaixo). Não confundir magnitude do afixo com redução percentual final.

- **[aquatic](affixes/armor/attribute/aquatic.md)** — SWIM_SPEED (ADD_MULTIPLIED_TOTAL) base 1, faixa declarada [0,1024], sync. LivingEntity.travel (251–265) multiplica fator de moveRelative pelo atributo no caminho de fluido padrão; moveInFluid com retorno true sai antes. ILivingEntityExtension.jumpInFluid e sinkInFluid usam ±0.04F multiplicado pelo atributo se WATER_TYPE, fator 1 nos demais fluidos. Modifica aceleração, não velocidade terminal universal.

- **[blessed](affixes/armor/attribute/blessed.md)** — MAX_HEALTH base 20, faixa declarada [1,1024], sync. LivingEntity.getMaxHealth lê valor; setHealth limita [0,max]; refreshDirtyAttributes chama onAttributeUpdated, que reduz vida acima do máximo (0–28). Mixin Apotheosis apoth_cacheLastHealthPct HEAD e apoth_updateHealthPct TAIL de detectEquipmentUpdates preservam proporção apenas para não-Player com vida/máximo positivos; não é heal. Jogador não recebe cura automática ao equipar. Exemplo não-Player 12/20 -> 16.8/28.

- **[elastic](affixes/armor/attribute/elastic.md)** — STEP_HEIGHT base 0.6, faixa [0,10]. LivingEntity.maxUpStep lê atributo (1–8), com piso 1 quando passageiro controlador Player; Entity.collide usa altura na coleta de candidatos e resolução de colisão (127,186,242). Afixo ADD_VALUE modifica teto de degrau, não salto/teleporte. Mudança material: Steadfast/Surefooted 8.9.0 podem limitar bônus positivo de STEP_HEIGHT na leitura getAttributeValue; instância armazenada não é alterada. Ver dossiê dos toggles.

- **[fireproof](affixes/armor/attribute/fireproof.md)** — BURNING_TIME base 1, faixa [0,1024], sync. LivingEntity.igniteForTicks (0–17) chama Entity.igniteForTicks(ceil(ticks*B)); igniteForSeconds converte floor(segundos*20). Entity.igniteForTicks só eleva o contador se novo valor excede o atual; setRemainingFireTicks direto contorna multiplicador. Reduz duração solicitada, não dano por tick nem contador existente; no novo AdventureEvents.tick ramo de queimadura solar continua setRemainingFireTicks(160), portanto não passa pelo afixo.

- **[gravitational](affixes/armor/attribute/gravitational.md)** — GRAVITY base 0.08, faixa [-1,1], ADD_MULTIPLIED_TOTAL. LivingEntity.getDefaultGravity lê atributo; Entity.getGravity retorna 0 se noGravity, senão default virtual; applyGravity subtrai G de Y. travel (7–53) limita G a min(G,0.01) em queda com Slow Falling; movimento normal usa G e levitação tem ramo próprio. getFluidFallingAdjustedMovement (0–100) retorna vetor inalterado quando G=0 ou sprint, em regra subtrai G/16 de Y; ramo de ajuste próximo do limiar retorna Y=-0.003. Não é força aplicada a projéteis nem fator universal de queda.

- **[ironforged](affixes/armor/attribute/ironforged.md)** — ARMOR ADD_VALUE, base 0 e faixa host declarada [0,30], composição e rota do dano idênticas ao Adamantine para o atributo efetivo. getArmorValue floor, BYPASSES_ARMOR não usa etapa; AA 2.11.0 fornece fórmula de mitigação com shred/pierce e dano de armadura negativa. Afixo não é dano nem proteção percentual direta.

- **[oxygenated](affixes/armor/attribute/oxygenated.md)** — OXYGEN_BONUS base 0, faixa [0,1024], ADD_VALUE. LivingEntity.decreaseAirSupply (0–53) usa AttributeInstance.getValue ou 0 se ausente; O>0 conserva ar se nextDouble>=1/(O+1), senão ar-1; p de consumo=1/(1+O). increaseAirSupply soma 4 limitado pelo máximo. baseTick (234–249) passa consumo/recarga a CommonHooks.onLivingBreathe: evento ajusta canBreathe/refill/consume; LivingDrownEvent pode cancelar/modificar dano quando ar<=0, usa DamageSources.drown. Não garante respiração aquática ou imunidade; sem nova fonte de dano criada pelo afixo.

- **[spiritual](affixes/armor/attribute/spiritual.md)** — AA HEALING_RECEIVED PercentageAttribute base 1, faixa [0,1000], sync. AttributeEvents.heal(LivingHealEvent) HIGH (0–36) multiplica amount pelo atributo do receptor e cancela se resultado<=0. Host LivingEntity.heal (0–31) consulta EventHooks.onLivingHeal, exige valor>0 e entidade com vida>0, soma e chama setHealth (clamp). Afixo ADD_MULTIPLIED_BASE altera receptor, não caster nem dano; não afeta rotas de cura que não passem pelo evento.

- **[stalwart](affixes/armor/attribute/stalwart.md)** — KNOCKBACK_RESISTANCE base 0, faixa [0,1], ADD_VALUE. LivingEntity.knockback (0–55) chama CommonHooks.onLivingKnockBack, retorna se cancelado, lê força e ratios X/Z do evento e multiplica força por 1-resistência; se <=0 não aplica impulso. Não generalizar para explosão, teleporte ou setDeltaMovement arbitrário.

- **[steel-touched](affixes/armor/attribute/steel-touched.md)** — ARMOR_TOUGHNESS ADD_VALUE, base 0, faixa host declarada [0,20]. getDamageAfterArmorAbsorb lê toughness float no offset 25–31; AA 2.11.0 usa para resistência a bypass R, default min(0.02*T,0.6), não soma diretamente à armadura. Fórmula e limites de configuração no dossiê compartilhado.

- **[timekeeping](affixes/armor/attribute/timekeeping.md)** — Mudança de JSON: adiciona categoria apotheosis:shield aos helmets/chestplate; grupos HEAD, CHEST e HAND (mão principal ou secundária). Magnitudes, raridades, peso, operação e exclusividade inalterados. AA COOLDOWN_REDUCTION base 0, faixa [-10,0.95], sync. AbilityCooldowns.applyCDR preserva B<=0; senão S=B*(1-cdr), retorna 1 se S<1, caso contrário Math.round(S) convertido a int. isOnCooldown/getRemaining recalculam pela leitura viva e timestamp, inclusive mudanças do equipamento; igualdade lastApplied+cooldown>=now ainda bloqueia com restante 0. startCooldown/clear agora chamam setData após mutar tracker; ALObjects.Attachments.COOLDOWNS serializa CODEC, sync com STREAM_CODEC e predicado sempre true, copyOnDeath. Correção frente ao histórico 2.10.1: não afirmar ausência de sync cliente na 2.11.0. API de cooldown nativa não torna todos os cooldowns de outros mods elegíveis.

- **[windswept](affixes/armor/attribute/windswept.md)** — MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL, base genérica 0.7, base Player 0.1F, faixa [0,1024]. Player.getSpeed lê atributo efetivo e aiStep alimenta setSpeed; LivingEntity.getFrictionInfluencedSpeed usa getSpeed * (0.21600002F / friction^3) quando onGround, caso contrário getFlyingSpeed; handleRelativeFrictionAndCalculateMovement passa resultado a moveRelative. Mudança material: Steadfast/Unhurried podem limitar bônus positivos de velocidade na leitura getAttributeValue, preservando base e minecraft:sprinting, sem apagar modificadores. Não é multiplicador universal de sprint, voo ou velocidade terminal.

Fortunate, Unbound e Winged permanecem históricos: inspeções iniciais de alguns consumidores realizadas, porém cadeia de loot/voo e detalhes de entrada/efeitos ainda não fechados para a versão física. Avançar nesses três antes de outro lote; não promover os demais 81 históricos por mera identidade de JSON.

## Hashes de membros adicionais

| JAR | Membro | SHA-256 |
|---|---|---|
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALCombatRules.class | e47331bdea31b733d001573a9da6505418d11f8035e51856f53508f673463fa4 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/mixin/CombatRulesMixin.class | da01741d691bbff7db96ef3e78af13d8c9768853336ef5fd6fa329b6d48abcd0 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$Attributes.class | 9ae7ecd5454d1fb4e92619e39766b71aed37f4a39984f29e6ea36a2352ba03d8 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$Attachments.class | 563d21a2608bfa1a87729deaf483f4550a2b8bc251412387beb252873feab9c5 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/AbilityCooldowns.class | 82ede5afc8e115573fcbd1c1202db8805f9dec8bff6828299aef9c8ee85aa710 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/CooldownTracker.class | db0953cf89d9765ba760d3146932d0f7135121329f764a8217d742d2188a23e5 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.class | 5ebb4273ed9297716790b82bc542cc6d9a97765168ad91110f75ad7801405738 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$EquipmentSlotGroups.class | e6e194924fb97504eb1eba718981003fd2eea2e401761f0138e499fb391ed872 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/modifiers/EquipmentSlotCompat.class | 727e632ee087544934c63c73086955698c1e303bd8daa0a613bc41fc18a6d87b |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/modifiers/StackAttributeModifiersEvent.class | 6521c8118a590bcadfaca6e321413c1da5f7a04de5c5bfefac7493d992447bf3 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/modifiers/StackAttributeModifiersEvent$StackAttributeModifiersBuilder.class | 6d4e220df04d3491b13fde6fad371079929157d1060cf1333137cf933bb0e97c |
| Placebo-1.21.1-9.9.4.jar | dev/shadowsoffire/placebo/util/StepFunction.class | 63f4461328c9b39ae1636e7b5a847150a3e8e0b716867f8401a1a25f76419bae |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/mixin/LivingEntityMixin.class | aa8fc048c03bda8aef6c4613f223acff6c0a8767c24cce75d5f4b1026f9688ab |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/AttributeToggleAffix.class | 7e3891d491b0fed72fade36a5fcc1b99449c1c56a2642c3e0da6058e58aa509f |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/attachments/AttributeToggles.class | 6e323ed784dd3f2507f337f5c0370352d68b648f037714be27450cd945e221ef |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/LivingEntity.class | 52130dfb8dc4b5c48ec1ef12bf19b40ff29f6e38fc25b02b94202553f75ce5f4 |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/Entity.class | 4f65b7d5d4628e9f10a6a23e5a0f68814520d8019f4bc001924cd752c00eed84 |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/player/Player.class | 277a886c7267e82baa4378282e3c892f16338c0a6a779f1cf361a0af7d7b09fd |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/ai/attributes/Attributes.class | efb890ebb672cf92ae5c6eceaf33af530de1278c8cb1afb8f3bb9a62e756eefa |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/NeoForgeMod.class | 98dc057e7bc44f959c9b8587e4f978230385a31ac20e8aa73a6991b279f874c4 |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/CommonHooks.class | 86c8a56c77fff474bf4fe90f0354ad32698f018b5e19dc52a2725ee5ff96c73e |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/extensions/ILivingEntityExtension.class | ad04e65a4d45b9af14e73865464dd349bdd52f329fb80ed9ae1c7fc1e41a99b8 |
| client-1.21.1-20240808.144430-srg.jar | net/minecraft/world/entity/ai/attributes/AttributeInstance.class | 734e75edbc569c72565a92e05653ae126fe554f4872faf72c0916463bef399ba |

Reprodução: consultar API Modrinth version_file/<SHA-1>?algorithm=sha1 para o artefato histórico; calcular SHA-1/SHA-256 dos arquivos; zipfile.ZipFile para listar membros, comparar json.loads e bytes .class; javap -classpath JAR -p -c para as classes e métodos citados, javap -v -p para Inject, Redirect, SubscribeEvent e BootstrapMethods. Para host, classpath client patch; universal; SRG nesta ordem. Sem descompilar/copiar implementação. Sem QA física ou garantia de interação com mixins concorrentes; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Continuidade — fechamento de armadura

O checkpoint de 13 migrações acima permanece histórico. [Lote complementar de 14 fichas](EVIDENCE-8.9.0-ARMOR-FLIGHT-REDUCTION-EFFECTS.md): Fortunate, Unbound, Winged, seis reduções e cinco efeitos. Agora 27/27 identidades das três famílias de armadura migradas, além dos cinco novos afixos 8.9.0 (32/99). Sem alteração do universo ou total de identidades certificadas. Próximo: breaker, em ordem de fichas e consumidores compartilhados.

## Continuidade — Breaker, abilities e radial

[Cinco contratos físicos migrados](EVIDENCE-8.9.0-BREAKER-ABILITY-RADIAL.md), 13/13 JSONs breaker iguais; somente 5/13 contratos atuais fechados, total afixos 37/99. Radial agrupado com Supermassive por consumidor comum. Próximo: quatro atributos breaker, Omnetic, Prosperous, Spelunkers, Swift. Nenhuma nova identidade.

## Continuidade — fechamento Breaker

[Oito contratos físicos migrados](EVIDENCE-8.9.0-BREAKER-ATTRIBUTES-LOOT-EFFECTS.md): Destructive, Experienced, Lengthy, Submerged, Omnetic, Prosperous, Spelunkers, Swift. 13/13 breaker atuais, 45/99 afixos stock atuais (inclui 5 novos). 882 registros não alterados; sem nova identidade. Próximo: família de afixos seguinte em ordem alfabética, verificando consumidores compartilhados.

## Continuidade — Generic e primeiros Melee

[Cinco contratos físicos migrados](EVIDENCE-8.9.0-GENERIC-MELEE-ABSORPTION-KNOCKBACK.md): Lucky, Telepathic, Berserking, Forceful e Vampiric. Generic 2/2, Melee 3/23, total 50/99 afixos atuais; 885 outros registros inalterados. Vampiric agrupado com Berserking por consumidor compartilhado. Próximo: Giant Slaying e Glacial/Infernal (cadeia de dano auxiliar), depois demais atributos Melee. Sem nova identidade.

## Continuidade — dano auxiliar Melee

[Três contratos físicos migrados](EVIDENCE-8.9.0-MELEE-AUXILIARY-DAMAGE.md): Giant Slaying, Glacial, Infernal. Melee 6/23, total 53/99 afixos atuais; 887 registros inalterados, sem nova identidade. Infernal agrupado por consumidor comum. Próximo Graceful, Intricate/Lacerating (crítico), Lengthy, Murderous, Piercing, Violent; preservar demais históricos.

## Continuidade — conclusão dos atributos Melee

[Sete contratos físicos migrados](EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md): Graceful, Intricate, Lacerating, Lengthy, Murderous, Piercing, Violent. 13/13 atributos Melee, 13/23 família Melee, total 60/99 afixos atuais; 883 registros inalterados, sem nova identidade. Próximo: Cleaving, Executing, Festive, Bloodletting, Caustic, Elusive, Omniscient, Sophisticated, Weakening, Thunderstruck. Agrupar consumidores compartilhados.

## Continuidade — fechamento de Melee

[Dez contratos físicos migrados](EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md). 23/23 Melee e 70/99 afixos atuais, 880 registros inalterados. KnowledgeEffect físico usa K*(A+1)-1, divergência explícita da fórmula histórica nas duas fichas. Próximo: Ranged. Sem nova identidade.

## Continuidade — Ranged: atributos e Looting

[Cinco contratos físicos migrados](EVIDENCE-8.9.0-RANGED-ATTRIBUTES-LOOTING.md): Agile, Elven, Streamlined, Windswept, Prosperous. 5/15 Ranged, 75/99 afixos atuais, 885 registros inalterados. Prosperous antecipado por consumidor comum de encantamentos. Próximo: Magical, Acidic, Blighted, Deathbound, Ensnaring, Fleeting, Grievous, Ivy Laced, Shulkers e Spectral. Sem nova identidade.

## Continuidade — Shield: reuso de evidência física

[Três contratos migrados com reuso SHA-exato](EVIDENCE-8.9.0-SHIELD-ATTRIBUTES-REUSE.md): Ironforged, Stalwart, Steel Touched. 78/99 afixos atuais, 3/11 Shield, 887 demais registros inalterados. Desktop offline; recursos da fonte pinada com hashes idênticos aos membros físicos previamente registrados e consumidores já auditados. Ranged e Shears bloqueados no delta por falta de evidência de seus callbacks próprios, sem perda do histórico. Retomar Ranged primeiro; não avançar runtime.

## Continuidade — Ranged e Weapon por fonte oficial da release

[Onze contratos estáticos migrados](EVIDENCE-8.9.0-RANGED-RELEASE-SOURCE-EFFECTS.md): dez Ranged restantes e Shredding. 15/15 Ranged, 3/3 Weapon; 89/99 afixos atuais, 78 SHA_EXACT_BINARY_BEHAVIOR e 11 PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY. Onze recursos da fonte oficial com SHA-256 idênticos aos membros físicos prévios; sem promoção ao grau de comportamento binário. 879 demais registros preservados. Desktop offline, paridade dos callbacks pendente; retomar Shears e Shield. Sem nova identidade ou implementação.

### Continuidade — Shears e Shield

Dez migrações restantes de afixos stock, sem novas identidades: [fonte pinada, hashes e cadeia causal](EVIDENCE-8.9.0-SHEARS-SHIELD-RELEASE-SOURCE.md). Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, distinto de SHA_EXACT_BINARY_BEHAVIOR. Modlist publicada ainda diverge da versão física anteriormente observada; nova inspeção física pendente.

## Complemento de fonte — limites globais de atributos

Os máximos vanilla 30 e 20 precedem as escritas de maxValue=200 e 100 no construtor de Apotheosis, confirmadas nas fontes 8.8.0 e 8.9.0. Ver [contrato individual](mechanics/armor-attribute-caps.md) e [dossiê](EVIDENCE-8.9.0-ATTRIBUTE-CAPS-AND-BOUNDARIES.md). Não reclassifica a prova física anterior.
