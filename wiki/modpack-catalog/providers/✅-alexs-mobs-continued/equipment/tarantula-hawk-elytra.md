# Tarantula Hawk Elytra

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:tarantula_hawk_elytra`.
- Registro binário: AMItemRegistry.<clinit> @1856–1867; factory $87.
- Classes/declaracões relevantes: ItemTarantulaHawkElytra 60057b61d4bb6604bbadc9384f2d5f2a69f4e37ca0343396433375b7bfa3a493; use, canElytraFly, elytraFlightTick, isUsable.

## Comportamento e escopo

Equipamento de voo com callbacks próprios; disposição anterior registra mobilidade. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver slot, duração/desgaste, condicionais de voo e delegação ao host. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado no binário — voo e desgaste

Factory `$87` Code `431221c78a1bd5fbb79ebff2b26e91793cc687a7cf324a7116d6be660c9ee2d1`: durabilidade declarada 800, UNCOMMON, AMCompat.glider, material TARANTULA_HAWK_ELYTRA. `canElytraFly` Code `e464673af3ff3265008063f13a17dd811720825c1569bc3d66e364aa19091198` delega a `isUsable`, Code `955c93786f2a35740cf6053e694634b40d3af1b110aa794bf91a27a04f0d3e9a`: damageValue < maxDamage-1. `elytraFlightTick(ItemStack,LivingEntity,I)Z` Code `46e283431bdc908590099a75ab5a34938d0287fdce3a56d59c44b20757375fc0`: somente servidor, quando (flightTicks+1)%20==0, solicita AMCompat.hurtAndBreak(1, CHEST); retorna true. `use` delega a ArmorItem.use. Não é consumo fixo de durabilidade efetiva na presença de modificadores; falta dispatch de voo host, helper glider e material/atributos. Sem afirmar autonomia total ou velocidade de voo.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.
