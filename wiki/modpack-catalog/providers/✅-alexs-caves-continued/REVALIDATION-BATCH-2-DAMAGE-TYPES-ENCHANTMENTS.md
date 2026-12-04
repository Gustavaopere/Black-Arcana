# Alex's Caves — Revalidação Lote 2 (Damage Types & Enchantments)

- **Versão Alvo**: 1.1.3
- **Metodologia**: Verificação de identidade de bytecode/recursos vs 1.0.10; política NO_MUTATION / fail-closed. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`.
- **Status**: Este documento **não** substitui selos 1.0.10, **não** certifica QA física, **não** promove equivalência funcional sem prova causal por objeto.

## Damage types (recursos JSON)

| Objeto | Recurso 1.1.3 | SHA-256 1.1.3 | Comparação com evidência 1.0.10 | Estado 1.1.3 |
|---|---|---:|---|---|
| acid | `data/alexscaves/damage_type/acid.json` | `482b88005a50092f022c4cc7058402d148a4102461d6fefcaf837dcb6e4f3b17` | Hash idêntico ao recurso 1.0.10 citado nos selos existentes | EQUIVALÊNCIA POR HASH DO RECURSO (não promove QA física/hook) |
| intentional-game-design | `data/alexscaves/damage_type/intentional_game_design.json` | `4146b42cc4a880583fd8e94600ec2bb34f70ac5d4249289932c627e3cac82a09` | Hash idêntico ao recurso 1.0.10 documentado na ficha `damage-types/intentional-game-design.md`; nome de arquivo usa underscore no JAR | EQUIVALÊNCIA POR HASH DO RECURSO (não promove QA física/hook) |
| nuke | `data/alexscaves/damage_type/nuke.json` | `c44737192a4999c35799e24bb3df4cd9ca77e8f58d5fce1c74a53a71f0170d92` | Hash idêntico ao recurso 1.0.10 citado nos selos existentes | EQUIVALÊNCIA POR HASH DO RECURSO (não promove QA física/hook) |
| radiation | `data/alexscaves/damage_type/radiation.json` | `e280db38a17bd5728ef6bbc061d6a4b1a849e062d6e17dedfbf256c7922612d1` | Hash idêntico ao recurso 1.0.10 citado nos selos existentes | EQUIVALÊNCIA POR HASH DO RECURSO (não promove QA física/hook) |
| raygun | `data/alexscaves/damage_type/raygun.json` | `dc1095e92e0695b302100993af8fafd72c8d6b948d90717e667a6ced2ae1bc35` | Hash idêntico ao recurso 1.0.10 citado nos selos existentes | EQUIVALÊNCIA POR HASH DO RECURSO (não promove QA física/hook) |
| dark-arrow | `data/alexscaves/damage_type/dark_arrow.json` | `a8c5a9d4d72a4c064c1b0fca923d2059eb6b718e9866fb8d19dc539bb0ffec93` | Recurso presente no 1.1.3; ficha 1.0.10 marcada CHANGED no cross-version exige revalidação causal de produtores/consumidores antes de promoção | PENDENTE REVALIDAÇÃO CAUSAL 1.1.3 |
| desolate-dagger | `data/alexscaves/damage_type/desolate_dagger.json` | `a8c5a9d4d72a4c064c1b0fca923d2059eb6b718e9866fb8d19dc539bb0ffec93` | Recurso presente no 1.1.3; ficha 1.0.10 marcada CHANGED no cross-version exige revalidação causal | PENDENTE REVALIDAÇÃO CAUSAL 1.1.3 |
| forsaken-sonic-boom | `data/alexscaves/damage_type/forsaken_sonic_boom.json` | `1a8c19b6e54d9030fb706055906dc1598ac20dd9e2fbc5813858855310bbbf30` | Recurso presente no 1.1.3; ficha 1.0.10 marcada CHANGED no cross-version exige revalidação causal | PENDENTE REVALIDAÇÃO CAUSAL 1.1.3 |
| gumball | `data/alexscaves/damage_type/gumball.json` | `70b62fe5851e5cbbb630f8dfb0202018fe7184f99c4b8bb19a98e68c4ed83687` | Recurso presente no 1.1.3; ficha 1.0.10 marcada CHANGED no cross-version exige revalidação causal | PENDENTE REVALIDAÇÃO CAUSAL 1.1.3 |
| spirit-dinosaur | `data/alexscaves/damage_type/spirit_dinosaur.json` | `82db1eedb1377b9cf24f35db29f646df542da43c7d2c96896ae0bace36014eb4` | Recurso presente no 1.1.3; ficha 1.0.10 marcada CHANGED no cross-version exige revalidação causal | PENDENTE REVALIDAÇÃO CAUSAL 1.1.3 |
| tremorzilla-beam | `data/alexscaves/damage_type/tremorzilla_beam.json` | `a059d2c010509db8d56f984d6d403a8901d1442d0ba47eff2f009c6998b58e9a` | Recurso presente no 1.1.3; ficha 1.0.10 marcada CHANGED no cross-version exige revalidação causal | PENDENTE REVALIDAÇÃO CAUSAL 1.1.3 |

## Enchantments (registro)

| Evidência | SHA-256 1.1.3 | Observação | Estado 1.1.3 |
|---|---:|---|---|
| `com/github/alexmodguy/alexscaves/server/enchantment/ACEnchantmentRegistry.class` | `60006fab1b3b29f5f93c8365416815a12770cf8877a059298cb4ee82f7a92f32` | Identidade de classe do registry é idêntica ao observado em 1.0.10; **não** prova por si só equivalência causal por encantamento (produtores, consumidores, parâmetros, efeitos). | EVIDÊNCIA DE REGISTRO - INSUFICIENTE PARA PROMOÇÃO POR OBJETO |

Os 13 encantamentos anteriormente classificados apenas pela identidade de `ACEnchantmentRegistry.class` permanecem **PENDENTES DE REVALIDAÇÃO CAUSAL 1.1.3** até prova por objeto: `astral-transferring`, `detonating-death`, `gamma-ray`, `herd-phalanx`, `plummeting-flight`, `precise-volley`, `rapid-possession`, `sea-swing`, `second-wave`, `seekcandy`, `sightless`, `soak-seeking`, `x-ray`. Os selos 1.0.10 permanecem válidos conforme suas fichas.

## Limites

- Hash idêntico de recurso/registro é evidência de identidade estática daquele artefato, não certificação automática de todo o contrato causal.
- Objetos CHANGED no cross-version não são promovidos sem revalidação causal diferencial.
- Ausência de hook mutador, QA física e certificação de perk permanece explícita.
