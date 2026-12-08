# Armor Attribute Caps

**✅ Contrato técnico estático — ampliação global dos limites dos atributos de defesa.**

## Identidade e proveniência

Apotheosis 8.9.0, mod ID apotheosis, Minecraft 1.21.1 / NeoForge / Java 21; fonte release 7dd7cec26830074f1745529eb8f1f533092733d0. JAR Apotheosis-1.21.1-8.9.0.jar, identidade física anterior SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist publicada ainda declara 8.8.0; a mesma operação foi confirmada na fonte 8.8.0. Sem nova prova binária. Identidade técnica: construtor Apotheosis(IEventBus), que modifica definições existentes minecraft:generic.armor e minecraft:generic.armor_toughness; não cria novo atributo, afixo ou cast.

## Ativação e parâmetros

Na construção do mod, após Apoth.bootstrap(bus) e bus.register(this), duas chamadas a ObfuscationReflectionHelper.setPrivateValue alteram o campo maxValue de RangedAttribute nos holders Attributes.ARMOR e ARMOR_TOUGHNESS para 200D e 100D. A fonte vanilla 1.21.1 declara base e mínimo 0 para ambos, máximos 30 e 20. A operação muda somente os tetos, não concede 200/100 pontos. N/A para raridade, equipamento, tier, seleção de entidade, alvo externo, custo, chance, cooldown, AOE e duração de cast: alteração global na inicialização.

## Consumidor e fórmula

AttributeInstance.calculateValue (espelho Yarn computeValue): X=B+soma ADD_VALUE; Y=X+soma(X*m_base); Z=Y×produto(1+m_total); RangedAttribute.sanitizeValue (Yarn clamp) devolve mínimo para NaN, senão clamp(Z,min,max). Após alteração bem-sucedida, sem outros escritores, limites [0,200] e [0,100]. O cache é recalculado quando dirty. Ex.: armadura bruta 42 passa a 42 (não 30); bruta 250 resulta 200. LivingEntity.getArmorValue aplica floor; rota de armadura recebe pontos inteiros e toughness float quando dano não ignora armadura. Apothic Attributes 2.11.0 ALCombatRules.getDamageAfterArmor consome esses valores; resistência a bypass default min(0.02*T,0.6), portanto toughness acima de 30 não aumenta esse fator default. Expressões custom podem usar T e modificar o cálculo. Fator default para armadura residual positiva a/(a+A), a=10 quando D<20, senão 10+(D-20)/2. Demais etapas independentes.

## Estado e integração

Definição compartilhada no registry em execução, não componente NBT individual. Instâncias conservam base/modificadores próprios; sem owner de dano novo. Authority de cálculo permanece host/AA. Perks devem consultar valor efetivo; não presumir cap vanilla nem reescrever maxValue/duplicar mitigação. Outros mods podem modificar a mesma definição; ordem efetiva, sucesso da reflexão no runtime, configs/datapacks e coexistência não executados. Sem hook mutador homologado.

## Validação

[Fontes fixadas, hashes e reprodução](../EVIDENCE-8.9.0-ATTRIBUTE-CAPS-AND-BOUNDARIES.md). PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Certifica operação explícita na fonte e cadeia estática, não execução física nem nova equivalência binária.

## Versão declarada 8.8.0 — contrato estático ativo

Apotheosis.java 8.8.0 a91bf132 mantém as duas chamadas reflection maxValue; delta 8.9.0 só adiciona payload. AA 2.10.1 oficial 686361b2c7b0e76bf4158890bb8a2e42ef805622, ALCombatRules a80c270603d127ce4cbb69918328eee593a201e9 igual à 2.11.0. Fórmulas e caps de 200/100 preservados; não inferir execução ou ordem de outros mods.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
