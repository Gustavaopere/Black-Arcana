# Enderiophage Rocket

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Ação de foguete acionada pelo uso do item ou por interação com bloco. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemEnderiophageRocket`, SHA-256 `4fc479c804130e833ea3d75239895c558096e4ef39755559bdcabd643b27ef3e`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/enderiophage_rocket.json`, SHA-256 `0d3e5814e0d979a58badf8074b6e345d82cfb4ad75d846747ea2bee0e0097aff`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): gate isClientSide @15, construtor EntityEnderiophageRocket(Level,ItemStack,LivingEntity) @30, addFreshEntity @33, Abilities.instabuild @41, shrink @50. useOn(UseOnContext): isClientSide @6, construtor alternativo (Level,Entity,double,double,double,ItemStack) @87, addFreshEntity @95, isCreative @103, shrink @111.

useOn tem três operandos 0.15d @49,65,81 na preparação das coordenadas; não são alcance, dano ou velocidade. A criação e consumo são pedidos ao host, não prova de aceitação.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

Caster/entidade e stack são argumentos dos construtores. Efeito, alvo, tempo de voo, propulsão, dano, owner persistente e eventual explosão dependem da classe EntityEnderiophageRocket.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Fechar os dois construtores, targeting, tick/impacto e possíveis efeitos de movimento; demonstrar custo, registry e aquisição.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @1758–1769; lambda$static$80 usa Properties sem durabilidade própria declarada. Receita: 1 capsid, 2 end_stone, 2 itens c:nuggets/iron → 3 foguetes. use @1–4 exige isFallFlying, senão pass @71; servidor tenta spawn e solicita shrink(1) se !instabuild. useOn cria em clickLocation+0.15×normal da face e shrink(1) se !isCreative; ambos descartam retorno de addFreshEntity. Sem cooldown próprio nessas entradas.
EntityEnderiophageRocket SHA-256 a17603b43451607c97479f7cdb95c2eb1f227abc66ee53bd2b76e622460483ef estende FireworkRocketEntity. Construtor (Level,DDD,ItemStack)V, Code SHA-256 2593b82d9b9bca3de8485f870d73f147a564a5f279e14ee5b04ab373ea23b298: @30–58 copia stack não vazio com tag para DATA_ID_FIREWORKS_ITEM; @61–91 v=(0.001×Gaussian,0.05,0.001×Gaussian); @94–109 lifetime=18+nextInt(14), 18–31 ticks declarados. Outro construtor setOwner @14; modo ligado ao voador escreve DATA_ATTACHED_TO_TARGET com ID do LivingEntity @19–33. tick()V Code SHA-256 313c9a485c996a07b0f751809286146b356202393a6598164f65dc9ac1588ed6: super FireworkRocketEntity.tick @1, incrementa phageAge, partículas END_ROD cliente. Propulsão, explosão/dano, persistência e término efetivo delegados ao host; verificar contrato herdado exato Minecraft/NeoForge 1.21.1 e registro antes da certificação.

Esta seção complementa as lacunas anteriores; preserva o estado parcial da 2.3.0. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$59, Code SHA-256 08d9c6dd73da81368625285653600c358f7229f11bef9f99920a5b4d56197871, bootstrap #135 liga construtor EntityEnderiophageRocket, ID alexsmobs:enderiophage_rocket, MISC, sized(0.5f,0.5f), fireImmune. Pendência: parâmetros de propulsão e efeitos herdados de FireworkRocketEntity relevantes ao contrato, não duplicar física do host.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Fechamento da fronteira nativa — publisher primário 2.1.13 (06/12/2026; contrato ainda parcial)

JAR `alexsmobs-2.1.13-neoforge+1.21.1.jar`, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Modlist documentada, sem nova confirmação física. CI [47685366215/job 146195559160](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685366215/job/146195559160) SUCCESS; artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa; old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, recalculado nesta sessão. Reprodução --old-consumer-output no coletor diferencial existente.

AMItemRegistry class SHA 739e00a4421a01af6e85d44885c708c618ba5e7ce6ccafd55e749e5b3a293b40, <clinit> Code 4dc3e8f5633bf7c1ec4651822f3b62b73a3594673826389a10c6f9239a855eb4 @1758–1769 registra enderiophage_rocket via bootstrap 175 e campo ENDERIOPHAGE_ROCKET; factory lambda$static$80 Code 44715d5845637128ad3e844eb75e903b2eb9b94f66f5952130cb628ae0866ddd cria ItemEnderiophageRocket com Properties padrão. AMEntityRegistry class SHA f249cbee5855209759190159308bfa0d3be670de8fae097f24264764e77f88b2, <clinit> Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7 @1018–1029 registra enderiophage_rocket, bootstrap253, campo ENDERIOPHAGE_ROCKET; lambda$static$59 Code 6d3a46b54234f852baf0786a90abfc942cc58426e46a6c1436164e874cc1a826, bootstrap134 para EntityFactory, MISC, sized(0.5f,0.5f), fireImmune. Receita 2.1.13 SHA 0d3e5814e0d979a58badf8074b6e345d82cfb4ad75d846747ea2bee0e0097aff, crafting_shaped, padrão [" C "," I ","EIE"], capsid/end_stone/c:nuggets/iron, resultado 3. Advancement usa trigger minecraft:inventory_changed, item alexsmobs:enderiophage_rocket e parent alexsmobs:alexsmobs/capsid; a receita e a janela do registry são as provas materiais de identidade/aquisição.

ItemEnderiophageRocket class SHA 4fc479c804130e833ea3d75239895c558096e4ef39755559bdcabd643b27ef3e, use Code 00d9058af2a113f53c973b157e7f8253481b64e02bd4bd286fbf2ea6643891e7, useOn Code 4282e63e8da807257c1bece92f8820e383f0549ce1071f02af9c5ede3f4249d4. Confirmados na versão primária os gates, geometria, shrink e retornos descritos acima. useOn @99–106 não possui guarda explícita de player nulo; não inferir segurança de chamada arbitrária. EntityEnderiophageRocket class SHA a17603b43451607c97479f7cdb95c2eb1f227abc66ee53bd2b76e622460483ef, construtor (Level,DDD,ItemStack)V Code 2593b82d9b9bca3de8485f870d73f147a564a5f279e14ee5b04ab373ea23b298; construtor com Entity Code 7ffc2d8bbe23e21a6b9b0346247bfa61eedce1417d434af83b979c10d7488a89 delega e setOwner @14; construtor com LivingEntity Code 5c463c17dd0de5e0ecc289fafc0bbbf05c39954370e195a43f37c373143c1dab usa x/y/z do portador, grava OptionalInt de ID em DATA_ATTACHED_TO_TARGET @19–33. getItem Code 7d1a368f6e5cb5727ea0331dace1a7017338f1c9fd38b31dcbbc04a7a9f5b9aa cria novo stack de AMItemRegistry.ENDERIOPHAGE_ROCKET, não retorna cópia do stack salvo. tick Code 313c9a485c996a07b0f751809286146b356202393a6598164f65dc9ac1588ed6: super.tick, phageAge++, cliente partícula END_ROD em (x,y−0.3,z), delta (Gaussian*0.05, −vY*0.5, Gaussian*0.05); não dano próprio. A fronteira residual é FireworkRocketEntity/Projectile do host exato, não o registry ou o consumo nativo. NO_MUTATION / PARTIAL; CI de coleta host no PR #1321.
