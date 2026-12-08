# Archmage Shulker Interception

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.ArchmagePetEntity.tick()V`.

Após super.tick, a cada 5 ticks de entidade, somente servidor (@5–20), consulta ShulkerBullet na AABB própria expandida em 10 blocos em cada eixo (@24–39). Se houver resultados, dispara animação interact e, para cada projétil, solicita 25 partículas POOF e remove com DISCARDED (@44–130). Não há filtro explícito por dono, alvo ou facção, nem limite de quantidade além da lista retornada.

## Parâmetros, custos, targeting e integração

Intercepção automática, não é cast nem dano. Sem débito de mana, item ou cooldown independente nessa rotina. Autoridade de remoção pertence à entidade vanilla; não contabilizar remoção como kill ou Mastery. QA: projéteis de origens distintas, borda da AABB e tick de remoção.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `0789156cafc5a00579f4a8101c59bb7bba6e28d4733e9b809502fea05782e5d2`; corpo JVM SHA-256 `2e5ec8abb2e92c6ee42d37db41b61f9afbedffd49b6d2d425e16d1d46fa849cd`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
