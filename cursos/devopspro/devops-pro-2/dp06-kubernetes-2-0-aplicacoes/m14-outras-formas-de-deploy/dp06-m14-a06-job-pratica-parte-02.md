---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 6
titulo: "Job - Prática Parte 02"
duracao: "07:05"
status: transcrita
conteudo_id: 815
video_id: "6b8dfd65-6ec7-4d71-ac0c-05142cbd0b49"
temas: []
---

# Job - Prática Parte 02

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [Job - Prática Parte 01](../m14-outras-formas-de-deploy/dp06-m14-a05-job-pratica-parte-01.md) · [CronJob - Introdução](../m14-outras-formas-de-deploy/dp06-m14-a07-cronjob-introducao.md) →

## Transcrição

**[00:00]** Bom, show de bola. Então, você já viu aqui como criar o job. Mas eu tenho aqui alguns parâmetros que eu posso adicionar no meu job para refinar a execução, para melhorar o desempenho da execução aqui do meu job. O primeiro, você já viu, que é o TTL. Que é o TTL, Seconds After Finished. É o Time To Leave do meu objeto aqui depois que ele é executado, mas eu tenho outros aqui também. O primeiro que eu quero mostrar aqui para você é o completions. O completions, ele significa quantas vezes eu tenho que executar o processo para assegurar que o meu job ou para garantir que o meu job foi realizado com sucesso. Para determinar que o meu job foi executado com sucesso. Digamos que eu tenha que executar a mesma rotina mais de uma vez, por qualquer motivo. Eu vou determinar isso no completion. Eu posso colocar aqui por, que eu tenho que executar duas vezes com sucesso para considerar que esse job foi executado com sucesso.

**[01:13]** Então, agora, o que vai acontecer? Se eu executar aqui, kubectl apply-f sorteador.yaml sorteador.yaml já vou colocar aqui até o comando também já, o watch kubectl get pod e também o job o que vai acontecer aqui, se eu executar agora dessa forma o que vai acontecer, ele vai criar aqui e agora você vê que o completions ele está em 2 ou seja, eu tenho que executar duas vezes para garantir que ele foi executado com sucesso esse job e aqui no caso não tem executado ainda nenhum, ele vai ficar executando aqui para mim até ter um sucesso, dois sucessos aqui na execução do meu job vai criar novamente e ele vai ficar nesse processo até duas vezes ser executado com sucesso mas aí entra um outro ponto faz eu tenho que executar mais de uma vez eu tenho que garantir que ele seja executado mais de uma vez faz sentido para eu ganhar tempo, eu executar rotinas em paralelo, executar aqui a mesma rotina mais de uma vez em paralelo para ganhar performance, ganhar velocidade aqui para completar aqui o mais rápido possível. Aí entra o segundo parâmetro aqui, que é o paralelismo, que é executar as rotinas em paralelo Então eu posso botar aqui por exemplo 2 E aí O que acontece?

**[02:52]** Se eu vir aqui No Apply novamente Ele vai alterar E agora ele vai executar Aqui no caso ele tinha completado Eu vou fazer o seguinte Ctr Delete Menos F Sorteador.yaml e vai remover aqui se eu aplicar de novo vai criar vai estar e aqui ó ele vai agora executar dois pods aqui concorrentemente executando aqui em paralelo e aí dessa forma eu tenho a vantagem de em teoria conseguir completar esse cara mais rápido pelo menos eu tenho mais chances de executar mais rápido no caso aqui ó um já foi aí como um já tá aqui como completed ele só executou mais um só faltava mais um inclusive aqui ó os dois estão completos.

**[03:45]** Então, você vê que eu tenho um desempenho maior aqui na execução, porque eu tô rodando em paralelo. É o mesmo princípio de computação, né? Então, aqui, deixa eu deletar. E eu tenho mais um aqui que eu quero mostrar pra você, que é o Backoff Limit. O que que é o Backoff Limit? São quantas falhas eu vou permitir que tem aqui na execução do meu job antes de eu considerar que esse job não foi concluído com sucesso então por exemplo posso botar aqui uma tolerância de seis execuções com falha antes de considerar que esse job cara ele não vai ser executado com sucesso inclusive o default é 6 mas eu posso por exemplo botar aqui sei lá 2 e aí agora que que vai acontecer eu vou executar aqui novamente e aí ou ele vai executar aqui a um completion duas vezes aqui, o complete do meu job, ou ele vai falhar duas vezes e ele não vai tentar novamente.

**[04:51]** Inclusive, acabou de acontecer isso aqui. Ele teve dois erros, ele não vai recriar novamente. O meu job foi considerado aqui que a execução falhou. Ele não vai concluir. Então, é importante você ter essas configurações no seu job para você conseguir definir um comportamento melhor, dependendo do que a sua aplicação vai rodar. Pô, sei lá, você está rodando um web scrap, que você vai capturar ali uma página web, informações de uma página web. Pode ser que a página esteja fora do ar, por exemplo. Você vai ficar tentando ali várias vezes e não vai conseguir. E depende de várias outras regras, isso pode acontecer aqui na sua aplicação e aí faz sentido você definir o backoff limit para você definir quantas falhas ele tem que ter para o job não considerar um sucesso na execução.

**[05:48]** Paralelismo, para você executar tarefas de forma paralelas e completar de uma forma mais rápida o seu job. E também a quantidade de vezes que você vai ter sucesso para considerar que o job foi executado com sucesso. E aqui o TTL, que é o Seconds After Finished, para ele fazer ali a limpeza dos objetos no cluster Kubernetes, certo? E é importante também, claro, toda vez que um job, ou melhor, um pod, ele for executado sem sucesso, você, às vezes, verificaria no log o que aconteceu. Beleza? Bom, legal. Então, o job faz essa execução pontual de um processo no cluster Kubernetes.

**[06:38]** Mas o job aqui é executado exatamente no momento que eu criei. E acabou de ser executado, já era. Nada mais acontece e aí eu tenho que fazer a execução novamente para fazer o mesmo processo. Mas, pode ser que eu queira executar isso de forma agendada. E aí, não entra aqui o job, entra o cronjob, que é o que a gente vai ver agora.

---

← [Job - Prática Parte 01](../m14-outras-formas-de-deploy/dp06-m14-a05-job-pratica-parte-01.md) · [CronJob - Introdução](../m14-outras-formas-de-deploy/dp06-m14-a07-cronjob-introducao.md) →
