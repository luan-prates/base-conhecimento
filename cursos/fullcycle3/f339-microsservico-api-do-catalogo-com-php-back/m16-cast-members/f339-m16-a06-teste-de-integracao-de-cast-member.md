---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Cast members"
aula: 6
titulo: "Teste de integração de cast member"
duracao: "05:37"
status: transcrita
conteudo_id: 11445
video_id: "fa229b98-cd8d-4c31-b8c3-009c1b8fc8b0"
temas: []
---

# Teste de integração de cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Cast members](f339-m16-cast-members.md)

← [Criar e testar o repositório de cast member](../m16-cast-members/f339-m16-a05-criar-e-testar-o-repositorio-de-cast-member.md) · [Criar api e teste e2e de cast members](../m16-cast-members/f339-m16-a07-criar-api-e-teste-e2e-de-cast-members.md) →

## Transcrição

**[00:00]** Então agora o que é que a gente vai fazer? Justamente um teste de integração para testar todas as nossas partes. Por que? A gente fez nossos testes unitários, teste parte a parte, onde testamos cada unidade do nosso projeto. E com isso então, por exemplo, a gente testou uma roda. Eu sempre utilizo esse exemplo que é o mais clássico e a melhor analogia. Vamos testar uma roda, vamos testar outra roda. Ambas funcionam perfeitamente separadas. Aí você vai lá e testa, por exemplo, uma bicicleta. A gente está montando uma bicicleta. Você vai lá e testa o quadro. O quadro, separadamente, está perfeito. Mas no momento em que a gente integra as duas rodas com o quadro, com o guidom, com o banco, aí começam os problemas. Começa a não funcionar direito, a roda funciona perfeitamente, mas a dimensão dela é maior. Então não encaixa ali naquele quadro. Enfim, com tudo isso é importante a gente testar também um teste de integração para verificar como que essas partes funcionam entre si. Quando pega o dado de uma parte e manda para a outra. Então o teste de integração funciona justamente para isso. Então vamos aqui criar o nosso teste de integração.

**[00:58]** Este é o nosso módulo. Testes. Já pronto isso. Eu vou pegar o de General dessa vez. Então vai ficar dentro de Feature. A gente tem aqui dentro de Core. Do nosso General e Category. Então eu vou copiar aqui essa partinha de General. Ctrl-Cne General. Copy. E vou colar ela aqui. Vou chamar ele de Cast Member. Esse aqui é o teste de integração de Cast Member. Temos nossos data sets. Vou começar aqui por arquivo. Aqui a gente define exatamente os itens que retorna. Lembrando que tudo isso aqui a gente viu muito bem visto lá no módulo de categorias. Onde a gente tem um teste onde eu retorno 0 itens para testar quando retorno diferentes possibilidades. Isso é importante para garantir que a integração está ok. No caso vai retornar um ID. Um ID qualquer.

**[01:56]** Então faz o ID aqui para mim. O Name. Aqui não retorna executive, retorna um type. Um created. Beleza. Se onde estiver active eu coloco um type. Se não estiver active eu coloco um type. Perfeito. Vamos para o nosso primeiro teste. Aqui a gente vai ter o nosso find. Onde estiver General eu vou colocar Cast Member. Onde estiver General eu coloco Cast Member. Aqui os nossos imports estão tudo ok. Pronto. Estou utilizando esse carinha.

**[02:48]** Deixe-me remover isso. Feito. Bem simples esse teste aqui na realidade. Vamos rodar esse cara aqui para ver se passa. Não passou. Agora a gente vê porque quando eu retornei dois registros aqui ele deu uma incompatibilidade. O tipo. Esse tipo aqui. Porque eu retornei um zero. O meu data set tem que ser um ou dois. A gente está garantindo a consistência dos dados também. Isso é importante. Agora sim. Passou. Esse teste aqui passou. Bem fácil. Agora vamos para esse aqui. Get General. Vamos dar o nosso Replace. Onde estiver General a gente coloca Member. Onde estiver General eu coloco Cast Member. Feito. Vamos testar o nosso Reception. Aqui no IsActive. Response é para a gente esperar um type. Subi. Veja que eu pego um Value. O que a gente está testando aqui? A gente está testando o nosso UseCase. UseCase. Noid. O nosso Response. Type. O que foi lá nesse Ditto de saída.

**[04:20]** Esse UseCase aqui. A gente tem esse. Saída. Aqui o nosso tipo a gente deixou como Int. Perfeito. Aqui eu passo simplesmente. Este. E Type. Pi. Caso 1. O Value a gente passou ali. No caso não é IsActive. Aqui é simplesmente Type. Perfeito. Agora dá para testar esse arquivo. Passou. Agora rodou todos os nossos testes. Crentei que o teste de integração vai funcionar. Lembrando que esse teste de integração a gente poderia sim bater no Elasticsearch. Não tem problema algum. Mas eu deixei essa tarefa tanto para o nosso teste de end-to-end. Porque a gente já faz isso. Estou no teste de end-to-end e sim a gente bate no Elasticsearch. Tanto no teste de end-to-end da API quanto no teste de end-to-end do GraphQL. Roda aqui todos os nossos testes. O abragante está tudo ok. E continua passando tudo certinho. Para desencargo de consciência o que a gente pode fazer? Deixa eu abrir aqui o meu terminal. E eu vou ver a nossa cobertura de teste. Vamos ver aqui. Pega um PKP. Artisan. Roda o nosso teste. Overarch. A nossa cobertura. 100%. Perfeito. Isso aí.

**[05:35]** E bora continuar.

---

← [Criar e testar o repositório de cast member](../m16-cast-members/f339-m16-a05-criar-e-testar-o-repositorio-de-cast-member.md) · [Criar api e teste e2e de cast members](../m16-cast-members/f339-m16-a07-criar-api-e-teste-e2e-de-cast-members.md) →
