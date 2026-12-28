---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 4
titulo: "Corrigindo erros de migrations nos testes com pest php"
duracao: "03:04"
status: transcrita
conteudo_id: 13089
video_id: "443965ec-624b-4fa0-94fb-080821150eb1"
temas: []
---

# Corrigindo erros de migrations nos testes com pest php

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Começando os testes de integração do repositório](../m09-camada-de-infra-de-planos/f340-m09-a03-comecando-os-testes-de-integracao-do-repositorio.md) · [Teste de integração do repositório validando persistência](../m09-camada-de-infra-de-planos/f340-m09-a05-teste-de-integracao-do-repositorio-validando.md) →

## Transcrição

**[00:00]** vamos continuar aqui agora a gente vai resolver este erro, faltam algumas configurações aqui do patch vamos começar aqui, neste testcase aqui eu já deixei o namespace correto, então este aqui é o testcase que é para importar não é do phpunit, atualiza primeiramente aqui segundo passo, você vai vir aqui no patch e aqui ó, você comenta, este carinha aqui ele já traz aqui ó refresh database, o que basicamente é? sempre que eu dou um teste, para cada novo teste, ele vai fazer um refresh database isso é bem importante, porque zera as tabelas e cria de novo se eventualmente não tiver é algo muito importante, lembrando que só faz isso para os nossos testes de integração integração e end-to-end beleza, então fiz isso ainda vai dar um erro já vai dar um erro aqui ó, falando que nossa tabela de planos não existe por que não existe? porque eu não criei um arquivo de migration eu vou, vamos ctrl-c aqui fazer transferência vou deletar este model poderia criar apenas o arquivo de migration, mas particularmente prefiro fazer assim, fica mais fácil vamos criar o nosso model de novo, php art-make2.model o nosso model de plano com um "-n", para criar o arquivo de migration também perfeito?

**[01:30]** vou ctrl-x aqui o nosso plano e faço replace, só para ter o nosso fillable está criado, agora olha o database migrations, criou o nosso novo migration de planos este cara aqui, ele é do tipo id o nosso nome definido vai ficar com o id e eu vou falar que ele é o nosso primary perfeito, o que mais a gente tem no plano? a gente tem um não sei se é melhor eu computar nome a gente tem um um text posso deixar um text, string, tanto faz vou deixar um string, que é aquelas validações do domínio uma quantidade de caracteres, uma description e acho que é isso, se eu conferir aqui o nosso plano o nosso plano, a entidade só para ver o que eu tenho, tem basicamente nome, description e o id, não tem ativo nada do tipo, bem simples mesmo é isso que eu preciso, vamos longe de qualquer coisa pego a php art-migrate, para criar esse novo arquivo de migration fizemos a nossa tabela de planos o teste em si não influencia nada e aqui eu coloco o nosso teste novo e passou agora eu dou um composer check para deixar todo o nosso código setting complete corrigiu e é isso que a gente precisa e bora continuar

---

← [Começando os testes de integração do repositório](../m09-camada-de-infra-de-planos/f340-m09-a03-comecando-os-testes-de-integracao-do-repositorio.md) · [Teste de integração do repositório validando persistência](../m09-camada-de-infra-de-planos/f340-m09-a05-teste-de-integracao-do-repositorio-validando.md) →
