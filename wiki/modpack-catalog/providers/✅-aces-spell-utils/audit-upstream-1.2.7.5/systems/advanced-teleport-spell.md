# Advanced Teleport Spell — sistema de Ace's Spell Utils 1.2.7.5

**Classe base abstrata:** `net.acetheeldritchking.aces_spell_utils.spells.AdvancedTeleportSpell` · **Extends:** `ExtendedAbstractSpell` · **Estado:** ✅ contrato estático source-pinned; hook e QA não homologados.

## Registro, ativação e propósito

- Nova base abstrata introduzida em v1.2.7.5 para feitiços de teleporte avançados. Herda de `ExtendedAbstractSpell` (que por sua vez herda de `AbstractSpell` do Iron's Spellbooks).
- **Sem registro próprio de feitiço:** não expõe `Spell` concreto nem instanciação via registry; serve como utilitário compartilhado para subclasses concretas (ex.: `EnderTeleportSpell`, `VoidTeleportSpell` existentes no pack). Não criar ficha por feitiço concreto inexistente no artefato.
- **Contrato observável:** fornece métodos `static` puros de resolução de destino de teleporte (standard e directional), validação de movimento real e classe de dados `AdvancedTeleportData implements ICastData`. Nenhum método `cast`, `onCast`, `tick` ou custo de mana declarado nesta classe.

## API e causalidade

- `solveStandardTeleportDestination(Level, LivingEntity, BlockPos, Vec3) → Vec3`: calcula destino seguro em bloco alvo (raycast + verificação de ar + line-of-sight + delta Y ≤ 3). Fallback: chão abaixo da entidade.
- `findStandardTeleportLocation(Level, LivingEntity, float maxDist) → Vec3`: usa `Utils.getTargetBlock` do Iron's para raycast até `maxDist` e delega ao `solveStandardTeleportDestination`.
- `findDirectionalTeleportLocation(Level, LivingEntity, float maxDist) → Vec3`: raycast direcional baseado no vetor de movimento conhecido da entidade (`getKnownMovement()`), ignora Y; delega ao `solveDirectionalTeleportDestination`.
- `solveDirectionalTeleportDestination(Level, LivingEntity, BlockPos, Vec3) → Vec3`: variação do solver standard com offset de BB baseado em `entity.position().normalize()`.
- `findDirectionalTeleportDestination(LivingEntity, double strength) → Vec3`: destino puramente vetorial `position + direction.normalize() * strength`; sem validação de mundo.
- `getDirectionalTargetBlock(Level, LivingEntity, Fluid, double reach) → BlockHitResult`: raycast customizado a partir de `eyePosition` na direção do movimento horizontal.
- `isActuallyMoving(LivingEntity) → boolean`: threshold quadrático `2.25E-4` sobre delta de posição entre ticks.
- `AdvancedTeleportData implements ICastData`: container de `Vec3 teleportTargetPos` com getter/setter/reset vazio; sem lógica de execução.

## Parâmetros, targeting e custos

- **Mana / cooldown / charges / duração:** N/A — esta classe não declara `getManaCost`, `getCooldown`, `getCastTime`, `getSpellCategory` nem `defaultCastData`. Subclasses concretas (fora deste artefato ou no Iron's) fornecem.
- **Targeting:** Raycast até `maxDist` (parâmetro de chamada) ou vetor de movimento; entidade viva como caster; bloco alvo ou direção horizontal.
- **Efeito autônomo:** nenhum. Apenas calcula `Vec3` de destino; a execução do teleporte (setPosition, sound, partículas, validações de servidor) cabe à spell concreta.

## Integração, estado e autoria

- Fonte `AceTheEldritchKing/Aces_Spell_Utils@main` (branch móvel, não fixada; instalação desta versão não demonstrada); JAR publicado `aces_spell_utils-1.2.7.5-1.21.1.jar`, SHA-1 `1890b948a0e4456b8d4df6c501170be03130759a`; Iron's source dependency 3.16.2 versus pack 3.16.4.
- `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`.
- Não homologar como hook mutador; não presumir que subclasses concretas existam no pack. Observar apenas como utilitário compartilhado de teleporte para contratos de spells downstream.

## Reprodução

Fontes oficiais da revisão correspondente ao JAR publicado 1.2.7.5: [AdvancedTeleportSpell.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/main/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/AdvancedTeleportSpell.java). JAR `aces_spell_utils-1.2.7.5-1.21.1.jar`, SHA-1 `1890b948a0e4456b8d4df6c501170be03130759a`. Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; Iron's instalado 3.16.4 versus build Ace 3.16.2; não inferir equivalência binária, linkage ou QA.