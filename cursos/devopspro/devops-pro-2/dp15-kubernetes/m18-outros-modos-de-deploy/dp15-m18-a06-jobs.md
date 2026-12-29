---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Outros modos de deploy"
aula: 6
titulo: "Jobs"
duracao: "13:56"
status: transcrita
conteudo_id: 137
video_id: "b83b9740-fa13-4c6c-abb2-5f88e19a143e"
temas: []
---

# Jobs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Outros modos de deploy](dp15-m18-outros-modos-de-deploy.md)

← [Job e CronJob](../m18-outros-modos-de-deploy/dp15-m18-a05-job-e-cronjob.md) · [Cronjob](../m18-outros-modos-de-deploy/dp15-m18-a07-cronjob.md) →

## Transcrição

**[00:00]** Para utilizar esse exemplo com o job, eu criei uma imagem onde é uma aplicação console que sorteia um número e verifica com o número que eu escolhi. Se forem iguais, ele encerra retornando 0, se não, ele retorna 255, no caso, gerando um erro. Vamos executar primeiro esse cara no docker para ver como é que ele funciona, vocês entenderem e depois a gente vai criar o job. Eu vou colocar aqui docker container run kubedev.io barra coleta e eu vou passar aqui os parâmetros, menos w no caso 5, que eu vou esperar ali gerar um delay de 5 segundos. Menos C, que é o choice.

**[00:46]** Eu vou colocar aqui 2, que eu estou escolhendo o número 2. E o menos M, que é o max. Que é o número máximo, que ele vai sortear de 0 até esse número. No caso, eu vou botar aqui 5. Vou executar. Então aqui, ele baixou a imagem E executou aqui ó, o número escolhido foi 2 Sorteado foi 3 Se eu for lá nos meus containers Docker, container LSA Tá aqui ó, retornou 255 Deixa eu executar novamente aqui E ver se eu tenho sorte não também não foi também não agora foi vou ver aqui docker container ls uma porrada de 255 e no final aqui, o zero que foi com sucesso então, a gente já viu que esse cara funciona vamos criar agora nosso job no kubernetes vou vir aqui job.eml e vou fazer o manifesto igual eu faço com deployment com statefulset, o da monset, por aí vai. Vamos lá, apibushon, no caso aqui eu uso o batch,

**[02:30]** opa, v1, ou seja, o apigroup é diferente. Coloco aqui o job, metadata, o codename, coleta job, vou colocar aqui o spec, oC eu vou especificar o template do meu pod. O SPEC do meu pod. No caso eu não preciso colocar aqui o metadata igual normalmente a gente faz. Eu não preciso criar labels e selectors.

**[03:18]** É mais tranquilo quando é com job. Coloco aqui agora containers. Colocar aqui o nome com job. Coloco aqui agora containers, colocar aqui o nome do job, imagem, vou colocar aqui, kubedev.io.boleto, utilizando essa imagem. E agora eu vou passar os argumentos. Opa! "-am", coloco aqui, no caso, 5.

**[04:14]** Mesma coisa que eu executei lá no doc. Deixa eu limpar aqui. E agora, vamos executar esse cidadão. O VCTL. Apply. F. Oprar. Jobs. Ah, verdade. Eu tenho que colocar o restart policy. O que o restart policy faz? ele define o que eu faço quando eu tenho algum erro na execução do container quando eu coloco always ele vai sempre restartar o container, certo? é o padrão por exemplo do deployment. Quando eu coloco onfail, eu estou falando para ele, olha, restart container sempre que tiver um retorno sem sucesso, ele vai sempre restartar. Ou eu coloco aqui never e ele nunca vai restartar. Eu vou colocar aqui como never, porque eu não quero que ele restaque. E agora sim, vamos aplicar.

**[05:25]** Beleza. MCTR, get pods. Ele já começou aqui a executar. Olha lá. Já teve a primeira tentativa. Já falhou. Próxima tentativa. Também falhou. Terceira tentativa e falhou. Vai para a quarta. Quarta tentativa. Quarta tentativa também falhou. Vai para a quinta tentativa também falhou. Agora é para a quinta tentativa. Falhou também. E agora ele está indo para a sexta tentativa.

**[06:19]** Que também falhou. Se eu instar aqui o meu job, eu tenho aqui o dado dele, quantas vezes ele precisa executar e quantas vezes ele completou. Quantas vezes ele precisa completar essa execução e quantas vezes completou. No caso, não completou nenhuma. Se eu executar aqui um describe, como ctr describe job, aqui eu tenho detalhamento, todos os pods que ele criou, a execução, a imagem, os argumentos, e eu tenho aqui a quantidade de falhas, a caseira ainda está mostrando como rodando, deixa eu até rodar de novo aqui, aí conta ainda como se estivesse executando, deixa eu até rodar de novo aqui. Aí conta ainda como se estivesse executando.

**[07:07]** Ah, estranho, mas enfim, aqui eu tenho cinco falhas, ele conta como se estivesse executando aqui ainda, mas nós já vimos que ele encerrou. No caso, quantas vezes eu preciso completar essa tarefa e quantas vezes eu rodo em paralelo. Pô Fabrício, eu posso rodar isso em paralelo? Pode, vamos fazer isso agora. E aqui em cima, aqui em cima já é o que eu executei antes. Então, por padrão, eu tenho aqui a definição de quantas tentativas eu posso fazer no caso são seis eu posso tentar um máximo de seis vezes ele vai tentar e executar esse esse job até entrar em modo backoff limit que é o modo que diz olha eu já tentei meu máximo de tentativas é falei não consigo mais é tentar e para ele considerar como encerrado estou achando até estranho que ele não já não considerou já aqui ó tem aqui três é já tem as seis tentativas e ainda não entrou em modo backoff limit, deixa eu limpar aqui ver aqui os pods, todos os pods já foram encerrados, é estranho não ter entrado com backoff limit, mas outro detalhe que eu também posso fazer aqui é o seguinte, eu posso ver os logs aqui, o Ctr, logs, aqui eu vejo todos os logs desse processo, dessa aplicação que eu rodei.

**[08:58]** Vejo aqui também, o Ctr, logs, a mesma coisa. Então eu consigo ver tudo o que aconteceu com spots que não executaram com sucesso. Posso até também ver os que foram, não tem problema. Deixa eu só voltar aqui no describe. É estranho não ter mudado aqui ainda o status, bem estranho, aqui ó, ele entrou agora em backoff limit, então o que que aconteceu, excedeu o número de tentativas que eu posso, por padrão no kubernetes é 6, tá, então pass passar os números de tentativas vamos agora mudar um pouco essas configurações eu vou ver aqui ó fechar aqui e vou mudar um pouco essas configurações do backup limit do paralelismo e eu faço isso aqui na especificação. Eu venho aqui, por exemplo, backup limit.

**[10:06]** Vou mudar para, sei lá, 20. Vou botar aqui também, paralelismo. Eu quero executar mais de um pod paralelamente para ter mais velocidade para executar, para completar essa minha tarefa. No caso, eu vou botar aqui, sei lá, 2. E eu também quero aumentar o número de tentativas, e eu também quero aumentar o número de sucessos que eu tenho que ter. No caso, aqui eu boto completions, eu quero que seja, sei lá, 3. Então, eu tenho que completar 3 vezes essa tarefa para considerar que ela está aceita, que ela foi concluída.

**[10:51]** Então vamos lá, vem aqui, deixa eu deletar primeiro esse job, vou botar aqui direto, e joga f joga não pode vir beleza dele ator o voto é que o apai e vai alterar o comportamento. Se eu vier aqui agora, get job, get pods, ele está rodando dois em paralelo. Antes ele só rodava um. Vamos ver aqui, está com erro, tem dois executando.

**[11:44]** Mais dois executando e toma erro. rodando, um foi completed, um foi executado com Vamos ver como está agora. Deixa eu aumentar aqui. Olha lá, tem dois rodando. Olha lá, agora eu estou com dois completed. agora eu estou com dois comprimidos então esse job também executou com sucesso. Aqui no caso é a criação. Eita, demorando a mostrar aqui.

**[13:09]** Certo, ó, nove falhas, três sucessos. Mostra aqui no evento. Mas aqui ó, ele já mostra que foi com sucesso três bem sucedidos então pessoal é assim que funciona o job eu consigo trabalhar executando essas rotinas em batch porém o job tem um detalhe ele executa uma vez e acabou você executa esse job e concluiu beleza você não tem ali é nenhum agendamento em cima dele para fazer agendamento você precisa do com job vamos dar uma olhada nele

---

← [Job e CronJob](../m18-outros-modos-de-deploy/dp15-m18-a05-job-e-cronjob.md) · [Cronjob](../m18-outros-modos-de-deploy/dp15-m18-a07-cronjob.md) →
