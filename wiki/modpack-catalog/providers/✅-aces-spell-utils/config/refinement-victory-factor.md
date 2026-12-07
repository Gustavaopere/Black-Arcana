# Refinement victory factor — config comum de Ace's Spell Utils 1.2.7.2

**TOML key exata:** `Refinement victory factor` · **field runtime:** `AcesSpellUtilsConfig.refinementDifference` · **default:** `1.5` · **config type:** `COMMON` · **Estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Registro, carregamento e efeito

- [`AcesSpellUtilsConfig.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/AcesSpellUtilsConfig.java) usa `ModConfigSpec.Builder.define` (bool ou double), cria `SPEC` e atualiza field a partir de `ModConfigEvent` no método `onLoad`.
- [`AcesSpellUtils.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java) registra configuração `COMMON` em arquivo `aces_spell_utils-common.toml`.
- **Consumidor:** `AbstractDomainEntity.onActivation()`. **Semântica:** Em colisões de domain, compara razões `otherRefinement/thisRefinement` e inverso com o fator definido para resolver vitória automática. Se nenhuma ultrapassa o limiar, os domains entram em clash.
- **Pontos críticos:** O comentário exige razão >1, mas a declaração usa `BUILDER.define(..., 1.5D)` sem validação numérica explícita nessa classe. Não afirmar validação dura nem dividir por zero com segurança; adicionar ticket de chunk e world-safety QA.

## API, escopo e QA

É uma **opção de configuração**, não feitiço nem registry de atributo. Não possui mana, cooldown, range, área, duração, projetil nem efeito autônomo. Outros handlers/entidades podem definir os recursos reais. Não criar mirror de lógica ou pipeline de mana/cast no Black Arcana.

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; JAR anotado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` não inspecionado; Iron's source dependency 3.16.2 versus pack 3.16.4. Config atual e side/lifecycle no modpack devem ser medidos. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`.

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** AcesSpellUtilsConfig.REFINEMENT_DIFFERENCE ConfigValue<Double>, chave TOML Refinement victory factor, campo static double refinementDifference, COMMON aces_spell_utils-common.toml.
- **Causalidade e consumidor:** AcesSpellUtilsConfig.onLoad(ModConfigEvent) copia REFINEMENT_DIFFERENCE.get() ao campo; AbstractDomainEntity.onActivation() consome fator após filtro espacial e exclusão de outro domínio não clashable ou mesmo owner não nulo. Primeiro testa otherRefinement/thisRefinement>=f; destrói este se true; senão testa inverso e destrói outro; senão marca clash recíproco.
- **Parâmetros:** Default 1.5D por Builder.define; comentário pede >1, mas não há defineInRange ou validação explícita nessa classe. Ex.: refinements 10/15, f=1.5: outro/este=1.5 → descarta este. 0/0 NaN, positivo/0 +Infinity; zero/negativo não guardado, f<=1 pode abrir primeiro ramo inclusive com refinements iguais. Refinement inteiro convertido a double antes da divisão.
- **Targeting:** Domínios AbstractDomainEntity na consulta AABB ±radius/2 e distanceTo<radius; não seleciona jogador, projétil ou alvo de dano. O valor atua na resolução dos domínios, não na definição de raio.
- **Custos:** Sem mana, cooldown, duração, chance ou custo próprio; altera branch de resolução da colisão, sem adicionar spell ou dano.
- **Estado e autoria:** Config comum persistida pelo host, campo estático atualizado em onLoad; valor efetivo do pack não observado. A comparação chama destroyDomain ou marca listas/flags do sistema, não garante resultado final da colisão em subclass ou cleanup de ticket/owner.
- **Integração:** Observar config e branches do clash; não usar como perk diretamente nem duplicar destruição, tick ou ticket. NO_MUTATION. `NO_MUTATION`, fail-closed.
- **Reprodução:** revisão Ace `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [AcesSpellUtilsConfig.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/AcesSpellUtilsConfig.java), [AbstractDomainEntity.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/entity/spells/AbstractDomainEntity.java), [AcesSpellUtils.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java). SHA-256 das fontes confrontados com [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json).
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` conforme [proveniência existente](../EVIDENCE-AND-PROVENANCE.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; build Ace 3.16.2, host instalado declarado 3.16.4. Não inferir execução de consumidor concreto, igualdade binária ou QA. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`.
