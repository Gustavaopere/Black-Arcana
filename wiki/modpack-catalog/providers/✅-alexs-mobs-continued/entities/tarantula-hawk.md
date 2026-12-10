# Tarantula Hawk

## Identidade e evidência

ID `alexsmobs:tarantula_hawk`; AMEntityRegistry.<clinit> @1069–1080, bootstrap 256; Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7. EntityTarantulaHawk SHA-256 6efbdf3887058cfeaf7adbfb87f222b8ac60f331c456ed281a1af7694a23f72c.

Publisher 2.1.13, Minecraft 1.21.1/NeoForge, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes; SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd; SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; não alegar fingerprint local. Evidência 48654038711 SUCCESS no HEAD b7859ed211aab6dae4c7210ecf72f6f7fc224faa, [artifact 16461571566](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48654038711/artifacts/16461571566), ZIP SHA-256 617c1cef78f229a65d7305b82162cd6d0dc718a7504b5efb3aea0318e2d8f4cb, JSON SHA-256 880ec3593c0cb3e60e57b40e1f31e5b2e254ed7b7434dc157c283aa7214f1ada; grupo recent_fauna_consumers, registry_census e resources. Complemento 48629656350 SUCCESS, HEAD ddda2a5f978fd5f0d05dc4f5b401a932e4a339da, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5, JSON SHA-256 e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f; grupo remaining_fauna_triage. Digests recalculados. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output nos respectivos HEADs.

## Contrato técnico observado

**Raiz independente:** domesticação, comando e transporte de item; a aplicação/dano terminal do veneno pertence a [Debilitating Sting](../effects/debilitating-sting.md), e a armadura a [Tarantula Hawk Elytra](../equipment/tarantula-hawk-elytra.md). Não duplicar ataque/efeito/spawn como nova raiz.
**Comportamento/custos:** mobInteract Code 90c5bb2b687211a4e09ea1b6e009e27dd6fae8b962f5990466dbbdadaec38434 @0–133: se não domesticada e item TARANTULA_HAWK_TAMEABLES, solicita usePlayerItem, evento EAT, som e incrementa spiderFeedings. A partir de 15, nextInt(6)==0 ou contador>25 solicita tame(player), evento 7; caso contrário evento 6. @134–206 domesticada e FOODSTUFFS com health<maxHealth: usePlayerItem e heal(5); saúde cheia PASS. @207–417 se nenhum resultado anterior SUCCESS, domesticada e dona/owner confirma: shift e mão principal vazia copia item, count=1, atribui e shrink(1) no stack; mão ocupada solicita spawn da cópia e limpa slot. Sem shift e item não food, alterna comando (incrementa, 3→0) e estado sentado; não inferir semântica integral de cada comando.
**Consumidor compartilhado (não contar de novo):** AIBury SHA-256 6f6ad6f16b3c96eeed6cfbfe26b4b89a76be6161c8213253bd49592bfa3f4b83; canUse Code baa334f4059ad46b557da7bfeebb0fa1f2e2b5bf99338471d36138c7edd9d7f5 exige dragging, target e genSandPos não nulo; continue Code b6bcff95ba2a86471922689a775c6b3a14888d1319044a070872cc86236e327f exige dragging, digTime<200, target, buryPos e bloco SAND. tick Code dd9dd19136653ee235f2a612748ffb1b403d67d6abe0f80e3dbb842eaa10e479 desliga flying, ativa dragging; a distância quadrada <9 inicia digging e captura posição da vítima; seta noPhysics, incrementa digTime, ejeta passageiros e posiciona vítima em stageY−min(3,0.05*digTime), navega a 0.85; antes disso aproxima areia a 0.5.
**Lacunas:** tags resolvidas, atributos, gates de comandos e produtores de dragging/posse, cleanup e persistência, usePlayerItem/settlement host. Não promover certificado do efeito já existente a esta entidade.

## Interoperabilidade

Provider mantém autoridade sobre execução, estado, custos, targeting e settlement. Pontos conceituais são parâmetros observáveis; não constituem hooks homologados. NO_MUTATION / fail-closed. Sem duplicar efeitos, consumo, dano ou spawn.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
