# Plague Spider Aspect

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.PlaguePetEntity.tick()V`.

A cada 8 ticks, summoner resolvido com horizontalDistanceSqr <400 recebe SPIDER_ASPECT: duração 500 se ausente ou 500-D se D<500. D>=500 não solicita. Próprio familiar recebe duração 15 ticks. Amplificador 0 e flags false/false/true; retorno descartado (@71–213).

## Parâmetros, custos, targeting e integração

Sem custo explícito. Falta verificar consumidor de SPIDER_ASPECT do Iron’s e merge de efeito; não afirmar escalada, movimento ou renovação cumulativa apenas pelo nome.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `137165ab7bea8d36a77a4672fa2c355123b64ccc2724635240604e9d77c8ce51`; corpo JVM SHA-256 `29fe2f0809c98e9eae0944bdda0f86dc00dc8ae1e9d793354868755fcda45a2e`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.

## Consumidor host — replay 47891099803

Iron's `SpiderAspectEffect.increaseDamage(LivingIncomingDamageEvent)V` code SHA-256 `6e256e0162c80d642b05d2fed77bacbcda0905c9e918442a04ff695358e75b2e`: source.getEntity é LivingEntity com SPIDER_ASPECT e vítima possui pelo menos um efeito cujo holder pertence à tag ModTags.AFFECTED_BY_SPIDER_ASPECT (lambda hash `59ae0f0be51f70a1fbc1c24500d7420814c39de7ca9d156e0039dedaf05f1351`). @64–89 setAmount(amount×(1+0,05×(amplifier+1))), amp 0 → 1,05 no evento, não dano final. Tag registrada @318–326 de ModTags.<clinit> com nome affected_by_spider_aspect. Falta conteúdo stock, anotação/registro do consumidor e semântica de merge; não inferir escalada ou imunidade. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135).

## Fechamento do consumidor — replay 47897813014

SpiderAspectEffect (classe SHA-256 3a0a90958d6b570179391da8dc310d598568e16d84d709fc9fcca76355ce2ef6) tem EventBusSubscriber; increaseDamage(LivingIncomingDamageEvent)V tem SubscribeEvent sem parâmetros explícitos. Recurso host data/irons_spellbooks/tags/mob_effect/affected_by_spider_aspect.json (SHA-256 509320f0334a689236e2e70a950f0ec4989b3dcb33f08b0a90ef1459412b64b9) declara replace=false e minecraft:poison como única entrada stock. Atacante com amp=0 solicita +5% do amount corrente no evento se vítima envenenada; datapacks podem expandir a tag. A aplicação de MobEffectInstance não promete refresh aditivo; estado efetivo pertence ao host. Não confundir com escalada, imunidade ou dano garantido. Ponto candidato: multiplicador no evento e condições de efeito, observar sem duplicar. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251) (saída ALSHANEX_51_NEXT/RESOURCE/REFERENCE/EVENT_METADATA). Contrato estático concluído, NO_MUTATION.
