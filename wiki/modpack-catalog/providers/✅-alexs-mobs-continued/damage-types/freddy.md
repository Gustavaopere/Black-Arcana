# Freddy

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; prova 2.3.0 preservada.** Tipo de dano independente, não novo cast nem certificação do ataque produtor.

## Identidade e parâmetros declarativos

`alexsmobs:freddy`; AMDamageTypes.<clinit> @14–25, classfile SHA-256 `a2cab97ac1b967031aaad8472dac95af7504a026bc5b91e110504173826c5bd7`. JSON data/alexsmobs/damage_type/freddy.json SHA-256 `6e5afd2e53f12d5450749e388fa8353cb0ecb0ccbaaf14b894863a4c03de9e46`; message_id=freddy, exhaustion=0.1, scaling=never.

## Fábrica, autoria e produtor

causeFreddyBearDamage resolve holder no level e cria DamageSource(holder,Entity) com entidade argumento como fonte. GrizzlyBearAIAprilFools.tick: dist<=6, LOS, flag5, leapTimer>=10. Hardcore solicita hurt(maxHealth−1) e setHealth(1) independentemente de resultado; outro modo solicita hurt(maxHealth+1000); stop. Não é garantia de dano aceito ou morte.

## Lacuna material histórica

Complementada na seção de fechamento N2 abaixo. Limites de host e QA continuam explícitos.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Minecraft 1.21.1 / NeoForge / Java 21; prova 2.3.0 separada; instalação atual não inferida.

### Identidade

AMDamageTypes.<clinit> @14–25; class SHA-256 a2cab97ac1b967031aaad8472dac95af7504a026bc5b91e110504173826c5bd7; JSON 6e5afd2e53f12d5450749e388fa8353cb0ecb0ccbaaf14b894863a4c03de9e46. Iguais nos dois publishers. message_id=freddy, exhaustion=0.1, scaling=never.

### Comportamento e cadeia causal

causeFreddyBearDamage(LivingEntity)DamageSource @0–37 resolve registry/holder FREDDY no level do argumento e cria DamageSource(holder,entity). Fonte é entidade argumento. GrizzlyBearAIAprilFools.tick em distância<=6, LOS e flag5 incrementa leapTimer, em 7 sinal visual87; >=10 reseta flag0 e tenta dano. Hardcore chama hurt(maxHealth−1) seguido de setHealth(1) sem gate do retorno de hurt; outro modo hurt(maxHealth+1000) seguido de stop. Não se garante dano aceito, morte ou sobrevivência. Tipo de dano não é o ataque inteiro.

### Parâmetros

scaling=never, exhaustion=0.1, mensagem freddy. maxHealth−1 ou maxHealth+1000 são argumentos do produtor, não constantes do tipo de dano. Nenhuma escala própria por amplifier/tier, raio ou duração.

### Targeting

Goal canUse adulto, AlexsMobs.isAprilFools (flag sazonal OU AMConfig.superSecretSettings), runDelay postdecrement<=0 e RNG nextInt(30)==0; reset 400+nextInt(350), procura Player dentro de 13, LOS e sem POWER_DOWN. canContinue exige alvo!=null e distância<26. Grizzly é fonte, Player é alvo selecionado pelo goal. Tipo não tem targeting autônomo. Config/sazonalidade efetiva do mundo não inferidas.

### Custos e estado

Sem mana, item, charge ou cooldown próprios do DamageType. Exhaustion declarada não equivale a custo de conjuração; execução/cadência do goal são nativas. Não reexecutar hurt nem setHealth via bridge.

### Integração e limites

O seletor gap_snapshot examina todos os recursos data/*/tags/damage_type/**/*.json e data/*/damage_type/*.json dos dois JARs pinados, inclusive namespaces diferentes. Nos dois relatórios remaining.json, o conjunto retido contém os dois JSONs de DamageType e quatro tags de entidade/item não relacionadas; nenhuma tag de damage_type fornecida pelo provider. Não se infere ausência de tags vanilla, datapack, overrides ou alterações no runtime implantado. Scaling/exhaustion são dados nativos; não se promete dano final, bypass, mitigação ou imunidade. A unidade certificada é o tipo de dano/fábrica nativos, não o ciclo completo da ação do mob. Code SHA-256 factory 759dced6968283dd85f666b7914f8b565f2c18211b0ec74e979bd1f89349d0ee; GrizzlyBearAIAprilFools class 45b4e9611183edb0f8bfa4d734ee1eab17f11474b9b04d9804f0dff1864af1d9 e tick b70bff70ca2c805aec3ee2a949f95077f62ffaf8ae8dc1522c8f3d6a54dc2598 iguais nos publishers. NO_MUTATION.

### Evidência reproduzível

CI 47598868027 / job 145922217631 SUCCESS / artifact 15967068079; ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; confronto independent.json 2.3.0 artifact 15962321343. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output e --old-independent-output.
