---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 18
titulo: "Integrando serviços na Elastic Cloud"
duracao: "12:15"
status: transcrita
conteudo_id: 7169
video_id: "a3549e0e-a363-4f62-a75e-231b80287603"
temas: []
---

# Integrando serviços na Elastic Cloud

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [Configurando Filebeat na Elastic Cloud](../m02-elastic-stack/f309-m02-a17-configurando-filebeat-na-elastic-cloud.md) · [Repositório do módulo](../m03-prometheus/f309-m03-a01-repositorio-do-modulo.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior, a gente parou no processo de instalação dos dashboards do Firebit, no nosso Kibana, lá na Elastic Cloud. E uma parada muito bacana, como eu estava mostrando aqui para vocês, a gente tem todas as opções aqui de instalar diversos recursos. Então, olha só que maneira. Eu tenho aqui o APM, onde ele instala o servidor do APM. Eu tenho aqui o Kibana, onde ele instalou. Perceba que tanto o Kibana está em uma zona de disponibilidade só, o APM está em uma zona de disponibilidade, mas o Elasticsearch é onde ele está pegando o mais pesado aqui para trabalhar. Então, isso é um ponto importante.

**[00:46]** Aqui é o valor que eu pagaria por hora no final das contas. E ele mostra aqui a arquitetura. Eu estou aqui com a parte de HiIO, ou seja, é uma máquina que fica trabalhando com disco rápido, depois eu fico com o Kibana, depois eu fico com o APM e aqui na zona 2, eu tenho também uma outra máquina aqui do Elasticsearch. Então, essa que é a grande sacada em relação a tudo isso. E no ponto Visual Studio Code, a gente viu que a configuração estava ok. Então, o que eu vou começar a fazer aqui? Eu vou acessar o nosso NGINX para ver se está mudando. Vou colocar aqui barra exemplo. Vou rodar aqui para ver se ele está funcionando. E agora, o que acontece? Aqui é onde a gente fez a configuração no Kibana, mas lá no Elastic Cloud. Então, isso é um ponto importante. Então, quando eu venho aqui, eu dou um check data e olha só, ele já recebeu o dado. Ou seja, quando a gente acessou o NGINX, ele já caiu. Então, ele vai falar o seguinte, NGINX logs dashboard. Então, ele já vai me mandar para o dashboard do NGINX aqui para mim. Eu não sei se você está lembrado, mas olha só, a gente já está rodando lá na Elastic Cloud. Então, isso aqui, faz uma diferença danada, porque a gente já está rodando em produção aqui e a gente não se preocupa com máquina, de forma geral. A gente pode botar até um auto scaling, a gente pode trabalhar

**[02:29]** e você tem paz de espírito para trabalhar. Uma outra coisa muito bacana é a mesma coisa, por exemplo, para trabalhar com métricas. A gente estava rolando aqui os nossos bits, a gente tem aqui a parte de métricas, eu tenho aqui o metric bit. Se eu for trabalhar com a parte de métricas na minha aplicação, o que simplesmente eu faço? Mudo, eu não vou usar mais esse serviço no Docker Compose, porque eu já tenho a parte de métricas rodando. O heart bit, mesma coisa. E se eu quiser fazer a configuração, o que simplesmente eu faço? Eu vou passar as configurações da Elastic aqui. Pessoal, a coisa fica muito mais fácil dessa forma, fala a verdade. A PM Server, aqui, de forma geral, eu não preciso nem configurar. O que eu vou ter que configurar, no caso, é o nosso Django. Então, eu chego aqui no Django, se eu for lá para cima, e se você olhar, olha só, ele pede o server URL, o service name e o service token do nosso APM.

**[03:51]** Então, você simplesmente completa essa informação. Deixa eu ver se eu entrar aqui no meu deployment. Eu consigo ter a parada simples aqui. Então, eu tenho o observability, aqui o APM copy endpoint, aqui do APM que a gente precisa. Então, vem aqui, e aqui ele vai mostrar aqui para gente, o server URL do meu APM. Então, vou colocar esse cara aqui. E daí, eu vou precisar colocar o APM server requires a token. E, provavelmente, o token que eu vou utilizar é esse cara aqui, que é o do meu CloudID. Aí, eu vou botar esse cara aqui.

**[04:44]** Se eu não me engano, é isso, galera. Tem que só dar uma confirmada. E daí, quando eu for rodar esse camarada, ele tem que fazer todas aquelas configurações aqui para mim, etc. Deixa eu olhar aqui. Cadê o nosso acesso? Ah, eu tenho um ponto fácil, inclusive, em relação, sem dúvidas, em relação à parte de tokens e tudo isso. Eu posso chegar aqui no meu camarada, chegar no meu APM. Cadê meu APM aqui? Eu vou dar um setup instructions, e ele vai passar a informação que ele quer.

**[05:32]** Ele passa aqui a informação. O token é esse cara aqui. Secret token, não é esse cara. É esse cara aqui. Server URL, esse cara aqui. E ele passa 4.4.3. Environment production. Posso até passar. Eu acho que é isso. Torcer para o nosso servidor, ele ficar, o nosso Django reiniciar automaticamente. Tracing middleware. Load Kibana objects.

**[06:20]** Adicionou. Launch APM. Vamos ver se ele vai conseguir fazer os nossos CodeProgress. E está aqui, galera. Aqui o nosso CodeProgress rodando. Olha só. Environment production. Latência. Vou aqui no meu CodeProgress. Já começou a aparecer. O erro aqui apareceu, naquele warning que a gente colocou, que a gente consegue trabalhar. Pessoal, falem para mim. Tem algo mais simples do que isso? Fala a verdade. Realmente a parada começa a ficar muito simples mesmo para trabalhar. Principalmente quando você tem Elastic Cloud, porque você simplesmente faz as configurações de alguns parâmetros.

**[07:07]** E tem uma parada aqui muito louca, que daí a gente começa a cair naquele ponto de alertas. Quando a gente está trabalhando com ele, eu posso falar quais tipos de alerta eu vou querer. Eu posso falar assim, eu quero criar um alerta baseado no meu error rate. Quando tiver muito erro, eu quero criar um threshold aqui. E vou falar para ele checar a cada tantos minutos o error rate. E eu vou falar o seguinte para ele. Quando o error rate estiver 30% a mais do que nos últimos 5 minutos, ele vai me mandar, por exemplo, no meu Slack. Ou ele vai me mandar aqui por e-mail, ou ele vai me botar no Jira, ou ele vai fazer aqui um server log.

**[07:56]** Ou seja, eu consigo escolher. Eu vou escolher o e-mail. Aí eu tenho que criar um conector. Não tem jeito. Eu passo o sender, eu passo o host e a porta para eu poder mandar a autenticação. Mas galera, olha só a facilidade que a gente acaba tendo. Porque eu consigo escolher o tipo de alerta que eu vou receber quando algo acontecer. Todas as configurações de alerta e tudo mais aqui é exatamente nessa pegada. Você simplesmente vai em alerta, ele vai mostrar as opções que você tem de alerta. Eu vou falar, olha, quando a minha latência estiver muito grande, eu vou checar a cada tanto tempo. E quando a minha latência, a média dela, estiver, por exemplo, acima de 50, porque os 50 estava média, nos últimos 5 minutos você me lembra e me avisa aqui, lá, sei lá, no Slack.

**[08:57]** Daí eu crio um conector para o Slack e coloco o webhook que a gente precisa do Slack e ele vai fazer os nossos alertas. Galera, isso é para a parte de métrica. Isso aqui é para a parte de qualquer coisa que a gente for rodar. Agora, uma parada que é muito bacana e que tem nessa versão, que inclui no Elastic Cloud, é o seguinte. É a parte de Service Map. Olha só que maneiro. Quando eu clico aqui em Service Map, ele está falando que provavelmente você tem um único serviço, mas ele faz mais ou menos como um tipo daquele QAli. Ele mostra o MySQL, o Postgres, mostra toda a conexão em volta daquele seu serviço que você está trabalhando.

**[09:46]** Então, isso aqui, galera, é algo que realmente ajuda muito a gente conseguir trabalhar. E uma outra coisa, se você perceber, é que ele consegue se ligar aqui que você está trabalhando com o Docker. Ele sabe quantos containers você está usando, ele consegue ter todas essas informações aqui para a gente. Então, pessoal, esse era o tour que eu queria dar para você na Elastic Cloud, usando o Elasticsearch, Kibana. Nesse caso, a gente botou o APM e os logs para rodar. Então, eu espero que você realmente tenha gostado do que você viu, porque faz muita, mas muita diferença mesmo com o que você trabalhou.

**[10:37]** Wesley, e as métricas e etc.? Eu posso chegar aqui nas métricas e ele fala, Wesley, olha, você tem que setar as métricas, tem que esperar. Será que não tem dado vindo em relação a métrica? Aí a gente pode fazer as configurações. E nas configurações, não é aqui, quer dizer, né? As métricas, a gente tem que mexer lá no nosso file bit de métricas. Eu tinha até comentado aqui para vocês antes. Então, se eu for aqui em bits, métric bits, eu passo o rosto que eu preciso e eu tenho todas as informações que eu quero trabalhar. Pessoal, era isso que eu queria passar aqui para vocês. Eu realmente espero que vocês tenham gostado.

**[11:22]** Eu realmente espero que agora a sua mente esteja um pouquinho mais, vamos dizer, aberta em relação a tudo que a gente viu sobre observabilidade. A Elastic Stack é uma stack absurdamente fantástica e eu não tenho dúvidas que ela vai te ajudar durante o seu caminho. Obviamente que tem muitos detalhes, mas esses detalhes você vai pegando no dia a dia. Eu acredito que com a base que você teve aqui, você já consegue trabalhar e mandar muito bem aí utilizando essa stack que realmente eu utilizo no meu dia a dia. Todos os nossos serviços aí, etc, a gente utiliza a Elastic Stack, inclusive na Elastic Cloud.

**[12:09]** Maravilha? Um grande abraço para vocês e até o nosso próximo vídeo.

---

← [Configurando Filebeat na Elastic Cloud](../m02-elastic-stack/f309-m02-a17-configurando-filebeat-na-elastic-cloud.md) · [Repositório do módulo](../m03-prometheus/f309-m03-a01-repositorio-do-modulo.md) →
