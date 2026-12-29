---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Métricas e monitoramento com Prometheus"
modulo: "AlertManager"
aula: 2
titulo: "AlertManager no Docker"
duracao: "11:06"
status: transcrita
conteudo_id: 222
video_id: "ce4eed17-77d3-4389-9d60-f8c6d6546d19"
temas: []
---

# AlertManager no Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Métricas e monitoramento com Prometheus](../dp09-metricas-e-monitoramento-com-prometheus.md) › [AlertManager](dp09-m04-alertmanager.md)

← [Alertas com Prometheus e AlertManager](../m04-alertmanager/dp09-m04-a01-alertas-com-prometheus-e-alertmanager.md) · [Alert Manager](../m04-alertmanager/dp09-m04-a03-alert-manager.md) →

## Transcrição

**[00:00]** Eu tenho aqui o composto que eu utilizei para inserir o Prometheus na nossa solução aqui da aplicação e o MongoDB. E agora chegou a hora de colocar o Alert Manager para funcionar aqui e trabalharmos com o Alert Manager. Mas a primeira coisa que eu vou fazer vai ser criar as regras do Prometheus para disparar os alarmes para o Alert Manager. Vou parametrizar aqui as minhas regras do prometeus para disparar os alarmes para o alert manager vou parametrizar aqui as minhas regras para isso eu vou criar um arquivo que vai ser justamente o alert.rules.yaml já que ele trabalha com estrutura yaml vou colocar aqui o final dele como yaml e agora eu vou criar essas regras eu inicio aqui com o campo groups e agora eu vou inserir a regra do mongodb mongodb e aqui eu boto as regras propriamente vou criar só uma regra pro MongoDB que vai ser o mongodb alert agora eu tenho que colocar aqui a expressão que é justamente a regra que vai ter que bater lá o que tem que acontecer com as métricas pra disparar esse alarme no caso vou utilizar aqui rate mongodb underscore op underscore counters counters underscore total vou colocar aqui um Type como query Type query, vou colocar aqui nos últimos 10 minutos

**[01:57]** certo? e vou colocar aqui maior que 0.15, por exemplo. Então, o que eu setei aqui? A minha expressão, a minha regra para disparar esse alarme vai ser que eu tenho que ter, num período de 10 minutos, 0.15 comandos de query rolando lá nas minhas métricas, certo? Em seguida, eu vou colocar aqui o for, que é a minha tolerância, quanto tempo que tem que ficar com esse valor para que ele dispare esse alarme. Por exemplo, digamos que passou lá para 0.16, mas ficou só por, sei lá, 3 segundos. Ele não vai disparar o alarme, que eu coloquei essa tolerância lá.

**[02:48]** Esse período é aceitável isso. Caso eu não queira, eu vou colocar aqui 0 segundos. Bateu, tem que disparar. Não tem problema. Mas eu vou colocar aqui 5 segundos. E agora eu vou colocar aqui colocar aqui novamente como eu fiz lá nas métricas as labels para especificar aqui para separar categorizar esse alarme no caso o time que tem que receber esse alarme é o time do MongoDB e agora vou colocar aqui a Annotations para poder enviar o dado a meu alerta botar aqui título pode colocar qualquer chidor está com muitas consultas beleza, aqui eu coloquei o servidor está com muitas consultas mas seria legal, seria mais específico se eu colocasse qual instância porque aqui eu estou trabalhando com o MongoDB apenas.

**[04:08]** Aí beleza, tranquilo que eu sei quem é que está com problema. Mas é interessante quando eu não sei qual é o servidor, quando eu tenho muitos servidores, colocar o nome ali da instância. E eu posso fazer isso utilizando aqui um template parecido com que a gente fez lá com o Helme no kubernetes já que ele também utiliza o Go eu vou criar aqui um template utilizando aqui labels.instance. Pô Fabrício, de onde é que você tirou isso? Tirei das configurações lá do Prometheus aqui ó, eu tenho lá a instância que tá rodando aqui no caso é o Mongo Exporter nove dois um meia, é o nome da minha da minha instância, então ele vai aparecer pra mim como esse cara.

**[04:58]** Então, beleza, já coloquei aqui e vou fazer aqui um outro alerta, vou botar agora o alerta da API vou botar aqui a regra de alerta da API, name, vou botar aqui rules alert lab api muitos acessos aqui eu vou botar essa expressão sum rate http underscore requests underscore received underscore total um minuto eu vou botar aqui maior que 1, não posso ter mais que uma requisição por segundo ok agora vou colocar aqui for, vou botar aqui 30 segundos então que qual é a regra que eu estou colocando?

**[06:27]** que eu não posso receber mais que uma requisição por segundo no período de 30 segundos continuamente certo? beleza já especifiquei aqui a minha regra agora eu vou colocar as labels vou colocar aqui o team web api, e aqui descrição novamente eu vou usar aqui esse template colocar aqui qual é o qual é a distância está com um número alto de acessos e aqui eu vou ainda fazer algo diferente vou colocar aqui em parênteses fechar aqui parênteses, vou fechar aqui parênteses e vou inserir aqui o valor, aqui value, aí vai me mostrar ali quantos por segundo.

**[07:57]** Ok, criei aqui as minhas rules para disparar o meu alarme. as rules para disparar o meu alarme temos eu preciso adicionar e eu vou inserir aqui como alerts.rules e adicionei aqui na configuração preciso adicionar também no meu container preciso mapear esse cara como um volume lá no meu container, no caso vou colocar como um arquivo, para isso vem aqui no meu prometheus e adiciono barra alet, deixa eu copiar aqui que senão eu posso acabar fazendo uma cagada escrevendo errado colar beleza e aqui eu boto no mesmo diretório eu só vou mudar aqui o que eu botei lá no prometeus vai ser o alert.rules então esse emul que eu criei vai virar o alert.rules lá o Prometheus

**[09:46]** docker container ls está lá, está rodando vamos dar uma olhada aqui no browser deixa eu abrir aqui opa localhost 9090 bom, carregou o meu Prometheus, vamos ver dos alertas aqui tá lá ó aqui já funcionando configurado esse os meus alertas inclusive mostra o diretório e quais são os alérgicos em verde porque ele está inativo não aconteceu não aconteceu o essa regra aqui na expressão então ele está de boa se eu vier aqui se eu clicar ele já até vai para a tela de query se eu executo deixa eu tirar esse cara aqui olha lá ele me mostra em qual o2, também está abaixo do que eu espero.

**[10:53]** Então está ótimo, configurei aqui o alerta, falta agora configurar o meu alert manager no meu Docker Compose para adicionar ele na minha solução e fazer o Prometheus se comunicar com ele.

---

← [Alertas com Prometheus e AlertManager](../m04-alertmanager/dp09-m04-a01-alertas-com-prometheus-e-alertmanager.md) · [Alert Manager](../m04-alertmanager/dp09-m04-a03-alert-manager.md) →
