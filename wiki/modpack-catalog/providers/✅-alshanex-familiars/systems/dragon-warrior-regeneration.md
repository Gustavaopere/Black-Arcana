# Dragon Warrior Regeneration

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.DragonWarriorPetEntity.tick()V`.

Somente servidor e entidade viva (@32–45). Incrementa regenTimer em cada tick; se estiver em cama, não executa o ramo de cura. Fora da cama, quando contador >=60, zera contador e, se vida < máxima, chama heal(1.0F) (@50–93). O contador também cresce na cama; portanto não afirmar intervalo mínimo de 60 ticks após sair dela.

## Parâmetros, custos, targeting e integração

Alvo é o próprio familiar; 1 ponto de vida solicitado (meio coração), não dano nem cura do dono. Não há débito de mana, consumível ou requisito de trinket no ramo. Persistência não demonstrada. A aceitação da cura depende do host; QA: cama, vida máxima, unload, modificadores de cura.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`; corpo JVM SHA-256 `fd2104a0e19b1a53d69bdf9c09f72699c75e5ac83559aae24a58b5757378694b`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
