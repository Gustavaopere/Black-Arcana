# Crimson Mosquito

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:crimson_mosquito`, AMEntityRegistry.<clinit> @202–213 #205, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityCrimsonMosquito SHA-256 d88f2fb4652969695bfd573e4e2e05e31daa60ca2d513af33860298fb1aceb9c. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`spit` acd8d696bdf7fdd28885086f0aeebf911cbb61e412901a3b408f9e08c0c7ef4d retorna se sick; cria EntityMosquitoSpit(level,this), direção relativa ao alvo Y em getY(1/3) menos projY + .2f*sqrt(dx²+dz² float), shoot1.5/inaccuracy10. Som/evento salvo silent; bloodLevel>0 decrementa1 antes de addFreshEntity cujo retorno é ignorado. Não exige bloodLevel positivo nesse método.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Produtor, impacto, targeting, recursos, ride/lifecycle; não duplicar Fly ou efeitos. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.
