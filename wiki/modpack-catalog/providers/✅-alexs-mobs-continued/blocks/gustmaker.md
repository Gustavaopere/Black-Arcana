# Gustmaker

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro block: `alexsmobs:gustmaker`.
- Registro binário: AMBlockRegistry.<clinit> @74–84.
- Classes/declaracões relevantes: BlockGustmaker b9c8383c310c5241d70f13ab7dfb9d7a02fe65a3f1a71f7377b0f0e714fac95a; neighborChanged, tick, tickGustmaker, getDispensePosition.

## Comportamento e escopo

Dossiê §7: empurrão associado a redstone. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver sinal, periodicidade, alcance, entidade produzida, força e alvo. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato de produção e consumidor EntityGust

`tickGustmaker` Code `d249e6e1fe7eba200f451e8b0e9120cccf5bdf91540ac16f79edf45f2716a7dc`: OR dos sinais vizinhos da posição, abaixo e acima. Se sinal e !TRIGGERED, tenta criar EntityGust quando posição carregada, direção normal de FACING multiplicada por 0.1 por eixo, marca Vertical quando eixo Y, spawn somente servidor, TRIGGERED=true e scheduleTick(20). Se TRIGGERED e callback marcado scheduled, agenda 20 e reseta TRIGGERED=false, inclusive com sinal ainda presente; `neighborChanged` passa false, `tick` true. Não afirmar período efetivo de 20 ticks contínuos sem considerar ciclo de reset e agendamento host. `getDispensePosition` Code `6e33579fc2a9ce0bc474ba56f64c1ad94bdd8633a12ff9dcfde3ada0af8884a3`: (x+0.5+0.7*stepX, y+0.15+0.7*stepY, z+0.5+0.7*stepZ).

EntityGust class `8db6bc0414c7003cd338b21996ae3cb03d3749f22d9b6f6d453f0daa0de87569`; tick Code `094859cc7d494c57c1ae78e0a034725feedad5605077ea0894daa6e09d15a8c7`: solicita discard tickCount>300, acima da altura máxima ou em água/bolha; consulta impacto em movimento, despacha não-MISS quando tickCount>4; `canHitEntity` retorna !isSpectator. `onEntityHit` Code `e25abb790c81ed6c8136af7d6b95447987c4be2d8d848c9979653000fb131110`: se outro gust, desloca outro ao ponto médio, soma vetores das direções e descarta this se ambos vivos; senão guarda entidade como pushedEntity. Tick limpa pushedEntity se distância>2; soma +0.063 ao deltaY dessa referência; consulta Entity na AABB inflada em 0.1, soma +0.068 ao deltaY, se ainda negativo zera Y e redefine fallDistance=0. Direção usada para avanço espacial vem de X_DIR/Y_DIR/Z_DIR sincronizados; delta interno recebe -0.05999999865889549 em Y. `onHitBlock` descarta no servidor se posição atingida é água. Não há hurt direto no tick projetado.

Persistência: `addAdditionalSaveData` Code `febda806d99ffd897932b2ffc4e0838f29437f4862174cdab8ee1143ee017d72` grava VerticalTornado e GustDirX/Y/Z; `readAdditionalSaveData` Code `423e502df2989353e8c345c06dd16ddaad8aeb343be2ddcfe60d7988be56e67e` lê GustDirX para os três eixos @8/28/48, não reconstitui Y/Z independentemente. Preservar observação, não corrigir runtime. Restam factory do bloco/entidade e limites/dispatch host de impacto e movimento.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeção binária sem execução de jogo; estado PARTIAL, NO_MUTATION.
