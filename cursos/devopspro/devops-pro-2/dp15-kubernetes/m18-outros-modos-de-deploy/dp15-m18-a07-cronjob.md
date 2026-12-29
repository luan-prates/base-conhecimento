---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Outros modos de deploy"
aula: 7
titulo: "Cronjob"
duracao: "16:12"
status: transcrita
conteudo_id: 138
video_id: "86c09442-acaa-4662-bc29-5c0602bd75d2"
temas: []
---

# Cronjob

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Outros modos de deploy](dp15-m18-outros-modos-de-deploy.md)

← [Jobs](../m18-outros-modos-de-deploy/dp15-m18-a06-jobs.md) · [Introdução](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a01-introducao.md) →

## Transcrição

**[00:00]** Como nós vimos no vídeo anterior, executar tarefas em batch com o Job é muito simples, muito fácil. Só que eu não tenho a opção de transformar isso com o Job em uma tarefa esquedulada. Criar rotinas, por exemplo, executar esse cara toda sexta-feira à noite, sei lá, uma hora da manhã. Eu não consigo fazer isso com o Job o job job não me dá essa possibilidade ele simplesmente executa e até que que foi definida para ele lá com o pode mas para fazer dessa forma de forma esquilada de forma cronológica onde eu tenho aí como colocar um agendamento, eu consigo utilizando um outro objeto do Kubernetes que é o CronJob.

**[00:49]** Com o CronJob eu tenho a possibilidade de fazer dessa forma agendando. E ele utiliza sabiamente, utilizando um padrão amplamente conhecido no mundo Linux, é o padrão do Chrome aquele formato difícil de entender no início do Chrome que você tem cinco asteriscos ali representando tempos diferentes no caso o primeiro ele representa minutos o segundo horas o terceiro dia do mês o quarto mês eo quinto dia da semana eu confesso que até tem dificuldade também em montar isso mas eu tenho um site aqui que eu utilizo muito quando eu quero setar esse recurso vou mostrar pra vocês também quando tiver criando com o meu job cara utiliza ele de boa sem problema nenhum não precisa guardar na cabeça, é bom ter ideia só das colunas mas assim esse esse site ajuda muito em relação a essas configurações que é realmente meio chato de fazer mas vamos lá para a criação do job para a criação desse job eu vou criar aqui no caso cronjob na verdade eu vou criar cronjob yaml e agora eu vou fazer a criação dele mesma coisa utilizando yaml criando manifesto ele é bem parecido com o job o formato do tempo ele tem um template ali para o job e só acrescenta ali o schedule bora fazer aqui para você ver API version batch cronjob metadata opa coloco aqui name coleta job spec eu crio aqui

**[03:07]** a especificação do meu cronjob o que vai levar aqui a especificação do meu cronjob eu vou ter o scheduler é isso aí, eu tenho que botar o schedulamento lá que eu tenho que colocar o agendamento dessa minha rotina no caso eu vou botar aqui para ele executar de 5 em 5 segundos minutos um espaço bota minuto e no caso o resto aqui vai ser asterisco ele vai executar todos os dias da semana todos os dias todas as horas todos os dias do mês e todos os dias da semana com a cada cinco minutos beleza agora eu vou colocar o meu job template que vai ser o que o mesmo job que eu executei aqui eu posso inclusive copiar esse cara eu copiei ele aqui e coloco ele aqui embaixo.

**[04:26]** Coloco ele aqui. Caso eu só vou deixar dessa forma aqui mesmo. É, deixa dessa forma aqui, não tem problema não. Vou ajeitar só aqui a inventação. Certo. E está aqui o meu crown job. certo e tá aqui o meu cron job simples assim é pegar o job, deletou, ctrl, apply, f, from job, Backoff Limit Ah!

**[05:33]** Faltou aqui o Spec Que é a especificação Do meu Job Opa! Então é só incluir aqui o spec tá, agora sim criou kubectl get cronjob ah, eu tenho o meu cronjob criado ele bota aqui, ó. Não tem nenhum ativo. Tem 6 segundos. Esperar ele ativar. Vou olhar aqui, ó. PubCTL GetJobs. Não tem nenhum ainda. Vamos esperar ele agendar aqui.

**[06:22]** Vamos ver de novo. Aqui, ó Agora sim eu tenho um ativo Cubicetr Get pod Ah, ele já está até rodando Até completou Aqui, se eu pegar aqui O job Ah, não, no caso ele está com 2, tem que completar mais um aí eu te pergunto o que vai acontecer se daqui a cinco minutos esse job ainda tiver execução e eu tiver que executar outro job aí depende do que você configura no concorrente pode ser o concorrente pode ser ele gerencia o que eu faço nessa situação o certo é você ver a política do que você está executando e ver qual é o melhor cenário mas os cenários você pode colocar configurado no concorrente pode ser o seguinte, você pode permitir que ele rode concorrentemente, vai estar um job sendo executado e outro vai ser criado e vão ficar os dois ali existindo numa boa. Você pode colocar como for bit, que ele vai fazer o seguinte pô, já tem um cara sendo executado eu não vou executar o outro e não vai estar um outro job vai deixar que lá que já está sendo executado rodando ou você pode colocar o replay o replay vai matar o job anterior e vai executar um outro logo em cima vamos dar uma olhada aqui vamos ver como é que tá esse aqui primeiro get job completou certo e eu vou diminuir aqui o tempo vou colocar aqui no caso sei lá

**[08:15]** um minuto colocar aqui um minuto vai ficar mais difícil e vou aumentar aqui o wait também pra sei lá 15 segundos aí vai demorar um pouquinho mais e eu consigo mostrar pra vocês aqui o exemplo. No caso deixa eu deletar ele aqui, pra gente não pegar o antigo. Ah, e o site que você pode setar esses valores é esse aqui, o Chrome Tab Generator. Aqui, eu vou colocar na plataforma também, o Chrome Tab Generator, e você coloca aqui. Eu quero uma rotina que rode todo minuto, aí você pode botar aqui a frequência de tempo certo? eu quero que rode todo minuto, toda hora ou então que rode só, sei lá, cada 12 horas todo dia todo mês e todo dia da semana ele vem aqui aí você bota aqui um comando normal, um comando qualquer e gera aqui e vai te mostrar você vai colocar esse range aqui de tempo vai colocar esse cara com string lá no schedule e pô eu quero que rode só sei lá eu quero que rode só os domingos você consegue colocar também executa ele vai colocar esse cara aqui e ele vai fazer esse comportamento para você então você consegue agendar essa forma utilizando essa ferramenta que facilitar o processo de criação

**[09:58]** vamos voltar lá eu vou rodar todo minuto e vou aplicar esse cara apliquei, deixa eu ver se ele já criou, get cron job ainda não criou, vamos ver se ele vai criar aqui Ah, criou aqui, vamos dar uma olhada, kubectl get jobs, aqui, já está executando, criou aqui mais um job, olha, kubectl get pods, aqui já está executando, vamos dar uma olhada quanto tempo falta para ele criar outro daqui a pouco ele está criando outro Ah, já criou um segundo.

**[11:12]** Deixa eu ver aqui, ó. Clicar em CTR, Get Jobs. Ah, eu tenho dois sendo executados. Tem até aqui, ó, dois já completos. Dois tarefas completas e as pods aqui ó eu tenho pods rodando de jobs diferentes, aqui também já completou só que pô agora eu quero mudar isso eu quero que ele por exemplo faça um replay sem problema eu boto aqui em concluir spores e boto e foi aí no caso ele vai fazer o rito e se dos jogos um detalhe cara eu vou aplicar novamente novamente ok não get jobs não tenho nada get cronjobs tá lá ó criado dá um tempinho para ele E aí Olá começou aqui ó clube CTL get jobs tá executando a duração vou ficar aqui no jobs porque aí a gente vai ver ele sendo eliminado e outro criado com a duração menor.

**[12:57]** Olha lá. Já criou outro. Opa. Acabou que eu puxei aqui, mas aqui ó já criou outro então aqui ele fez um replace agora eu quero fazer o seguinte eu quero criar como forbid eu quero que ele ignore, p, tá em execução ainda? Pô, então, beleza, tá tranquilo Não faz nada, ignora essa rodada aqui Só clicar Vamos ver agora, get jobs, ainda não tem nenhum Get clone jobs, deixei ele criar aqui Agora já criou, vamos dar uma olhada nos jobs, olha lá, tem 18, 19, 20, 21 segundos Olha lá, passou, agora completou, completou bem perto do momento. Deixa eu fazer o seguinte, eu vou aumentar aqui de 15 15 cara eu vou botar 60 aí não vai fazer de jeito nenhum vou deletar aqui e agora eu vou aplicar de novo

**[14:41]** beleza pegar aqui o cronjob ... ... ... ... criou, vamos dar uma olhada na execução agora ele não vai conseguir E aí E aí E aí E aí E aí E aí em execução e não subscreveu. Se eu olhar no cronjob, está lá.

**[15:46]** De boa. Por quê? Porque eu botei com forbid. Perte esse ciclo. Você não vai executar nada. Você vai deixar esse job ser finalizado. Então, é assim que eu trabalho com o cronjob. É muito simples. Tão simples quanto utilizar o job, só que tem ali o esquedulamento para te auxiliar no seu processo com o Kubernetes, você não precisa mais de nenhuma ferramenta para gerenciar isso

---

← [Jobs](../m18-outros-modos-de-deploy/dp15-m18-a06-jobs.md) · [Introdução](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a01-introducao.md) →
