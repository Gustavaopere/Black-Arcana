# Extended Abstract Spell — sistema de Ace's Spell Utils 1.2.7.5

**Classe base abstrata:** `net.acetheeldritchking.aces_spell_utils.spells.ExtendedAbstractSpell` · **Extends:** `io.redspace.ironsspellbooks.api.spells.AbstractSpell` · **Estado:** ✅ contrato estático source-pinned; hook e QA não homologados.

## Registro, ativação e propósito

- Nova base abstrata introduzida em v1.2.7.5 para feitiços com controle fino de animações de início/fim de cast. Herda de `AbstractSpell` do Iron's Spellbooks.
- **Sem registro próprio de feitiço:** não expõe `Spell` concreto nem instanciação via registry; serve como camada intermediária para subclasses (ex.: `AdvancedTeleportSpell`, outras spells custom do pack). Não criar ficha por feitiço concreto inexistente no artefato.
- **Contrato observável:** sobrescreve `getCastStartAnimation` e `getCastFinishAnimation` para suportar listas aleatórias de `AnimationHolder`; expõe `hasRandomStartAnim`, `hasRandomEndAnim`, `startAnimations()`, `endAnimations()` (defaults vazios/false). Nenhum método `cast`, custo de mana, cooldown ou targeting declarado nesta classe.

## API e causalidade

- `hasRandomStartAnim() → boolean` (default `false`): se true, `getCastStartAnimation` sorteia um `AnimationHolder` de `startAnimations()` via `Random`.
- `hasRandomEndAnim() → boolean` (default `false`): se true, `getCastFinishAnimation` sorteia de `endAnimations()` (bug conhecido: usa `startAnimations().size()` no índice aleatório).
- `startAnimations() → List<AnimationHolder>` (default lista vazia): sobrescreva para fornecer animações de início.
- `endAnimations() → List<AnimationHolder>` (default lista vazia): sobrescreva para fornecer animações de fim.
- `getCastStartAnimation() → AnimationHolder`: delega para super se não random; caso contrário sorteia.
- `getCastFinishAnimation() → AnimationHolder`: delega para super se não random; caso contrário sorteia (com o bug do size).

## Parâmetros, targeting e custos

- **Mana / cooldown / charges / duração / categoria:** N/A — herda defaults do `AbstractSpell` do Iron's; subclasses concretas definem.
- **Targeting:** N/A — esta classe não implementa targeting; subclasses decidem.
- **Efeito autônomo:** nenhum. Apenas política de seleção de animação de cast.

## Integração, estado e autoria

- Fonte `AceTheEldritchKing/Aces_Spell_Utils@main` (branch móvel, não fixada; instalação desta versão não demonstrada); JAR publicado `aces_spell_utils-1.2.7.5-1.21.1.jar`, SHA-1 `1890b948a0e4456b8d4df6c501170be03130759a`; Iron's source dependency 3.16.2 versus pack 3.16.4.
- `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`.
- Não homologar como hook mutador; não presumir que subclasses concretas existam no pack. Observar apenas como utilitário de animação para contratos de spells downstream. O bug do `startAnimations().size()` em `getCastFinishAnimation` deve ser notado se subclasses usarem `hasRandomEndAnim=true`.

## Reprodução

Fontes oficiais da revisão correspondente ao JAR publicado 1.2.7.5: [ExtendedAbstractSpell.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/main/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/ExtendedAbstractSpell.java). JAR `aces_spell_utils-1.2.7.5-1.21.1.jar`, SHA-1 `1890b948a0e4456b8d4df6c501170be03130759a`. Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; Iron's instalado 3.16.4 versus build Ace 3.16.2; não inferir equivalência binária, linkage ou QA.