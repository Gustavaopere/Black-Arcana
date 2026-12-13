# Material de joia · Spellstained Diamond

**Perfil externo fornecido pelo Codex** · `apprenticecodex:spellstained_diamond`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Contribui com parâmetros na composição de joias. A elegibilidade depende do desenho, do tipo de bônus e da peça equipada.

## Ativação e consumidores

Iron’s Gems ’n Jewelry 2.0.2 (#340) lê o material. `GemsCompat.register` testa `irons_jewelry` para registrar a ação própria. Os campos são alternativas usadas pelo bônus escolhido. Ter o ingrediente no inventário não aplica todos os campos. Para a categoria de impacto, conferir [o filtro adicional](triggers-irons-jewelry-projectile-hit.md).

## Parâmetros e custos

Ingrediente `apprenticecodex:spellstained_diamond`, qualidade declarada 2.25. Atributo `irons_spellbooks:mana_regen`, coeficiente `0.15`, operação `add_multiplied_total`. `AttributeBonusType.modifier` @93 multiplica o coeficiente pelo fator recebido antes de construir o modificador por slot. O campo de efeito negativo oferece `irons_spellbooks:soul_burn` para consumidores dessa categoria.

`ApplyEffectAction.apply` solicita `apprenticecodex:mana_regeneration` no próprio portador por 100 ticks, com amplificador `a = trunc(clamp((q − 1) × 1.0, 0, 2))`. A chamada a `addEffect` em @32 pode competir com um efeito existente. Mana Regeneration multiplica o atributo de recuperação pelo fator 1 + 0,25 × (a + 1). Nos campos escaláveis, `QualityScalar.sample(double)` @0–96 usa base + (q − 1) × scalar, piso e teto quando indicado. q é a qualidade passada pela ação da peça. A qualidade do ingrediente isolado não garante esse valor. Custo de cast, projétil e área próprios do perfil são N/A.

## Autoria e ciclo de vida

A joia e o evento externo determinam o portador, a qualidade e o disparo. O servidor aplica o resultado. O perfil é dado estático do pacote, sem contador de Mastery ou estado de proprietário no material. A aceitação final depende dos listeners e do estado da entidade.

## Contrato de integração

O JSON é uma extensão real de dados. Uma perk sobre qualidade ou coeficiente deve observar o bônus que foi efetivamente selecionado e a instância da joia. Evitar repetir efeito por ingrediente ou tooltip. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[GemsCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/gems/GemsCompat.java) · `007e9914da90cc19` · [ManaRegeneration](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/effect/ManaRegeneration.java) · `88419d5b8d12ff94`

- `data/apprenticecodex/irons_jewelry/material/spellstained_diamond.json` · SHA-256 `6352839c1daad9e6108fcf119dfc30322250ed279c0e968211d480d49f4f5415`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.compat.gems.GemsCompat`

**NÃO VERIFICADO em jogo.** Variar qualidade, peça, categoria de bônus e troca de slot. Conferir o efeito final ao recarregar os dados.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
