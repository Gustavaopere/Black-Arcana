# Material de joia · Bullet Rune

**Perfil externo fornecido pelo Codex** · `apprenticecodex:bullet_rune`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Contribui com parâmetros na composição de joias. A elegibilidade depende do desenho, do tipo de bônus e da peça equipada.

## Ativação e consumidores

Iron’s Gems ’n Jewelry 2.0.2 (#340) lê o material. `GemsCompat.register` testa `irons_jewelry` para registrar a ação própria. Os campos são alternativas usadas pelo bônus escolhido. Ter o ingrediente no inventário não aplica todos os campos. Para a categoria de impacto, conferir [o filtro adicional](triggers-irons-jewelry-projectile-hit.md).

## Parâmetros e custos

Ingrediente `apprenticecodex:bullet_rune`, qualidade declarada 1.5. Atributo `apprenticecodex:spellgun_ammo_conservation`, coeficiente `-0.05`, operação `add_multiplied_total`. `AttributeBonusType.modifier` @93 multiplica o coeficiente pelo fator recebido antes de construir o modificador por slot.

Somente o parâmetro de atributo. `SpellgunAmmoConsumption.consumeChance` limita a leitura final a [0,1]. O sinal negativo reduz a probabilidade de consumir. Em `shouldSkip`, probabilidade zero preserva sempre e 1 consome sempre na rota ordinária. Não deduzir economia fixa de mana. Nos campos escaláveis, `QualityScalar.sample(double)` @0–96 usa base + (q − 1) × scalar, piso e teto quando indicado. q é a qualidade passada pela ação da peça. A qualidade do ingrediente isolado não garante esse valor. Custo de cast, projétil e área próprios do perfil são N/A.

## Autoria e ciclo de vida

A joia e o evento externo determinam o portador, a qualidade e o disparo. O servidor aplica o resultado. O perfil é dado estático do pacote, sem contador de Mastery ou estado de proprietário no material. A aceitação final depende dos listeners e do estado da entidade.

## Contrato de integração

O JSON é uma extensão real de dados. Uma perk sobre qualidade ou coeficiente deve observar o bônus que foi efetivamente selecionado e a instância da joia. Evitar repetir efeito por ingrediente ou tooltip. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[GemsCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/gems/GemsCompat.java) · `007e9914da90cc19` · [SpellgunAmmoConsumption](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellgunAmmoConsumption.java) · `4fd34bbf50429716`

- `data/apprenticecodex/irons_jewelry/material/bullet_rune.json` · SHA-256 `d93399b364a8ea83b69b3e7e17c69159564908357a41c193ade7054e0a70342d`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.compat.gems.GemsCompat`

**NÃO VERIFICADO em jogo.** Variar qualidade, peça, categoria de bônus e troca de slot. Conferir o efeito final ao recarregar os dados.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
