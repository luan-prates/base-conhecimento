---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 25
titulo: "Disparando alarmes"
duracao: "10:18"
status: transcrita
conteudo_id: 7179
video_id: "144e4fd5-0973-4a83-b822-15b8db92552c"
temas: []
---

# Disparando alarmes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Configurando alerta no Grafana](../m03-prometheus/f309-m03-a24-configurando-alerta-no-grafana.md)

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai pegar aquele channel que a gente criou do alerta e a gente vai colocar aqui no nosso gráfico. Então quando a gente passar de um determinado valor, o que vai acontecer? Simplesmente o alerta vai disparar para o nosso chat, nosso bot aqui do Telegram. Legal? Então vamos nessa aqui pessoal. Negócio é o seguinte, pra ficar as coisas um pouco mais claro, eu vou passar aqui o Handler, aqui Home, tá? Pra ficar melhor aqui pra gente. Porque daí a gente fica apenas com o dado pra ele passar. E agora, o que que eu vou fazer simplesmente? Eu vou clicar aqui em alerta, vou criar um novo alerta e aqui ó, e aqui o que que eu vou fazer? Ele vai fazer a seguinte coisa.

**[00:48]** Tá vendo que tem um coraçãozinho aqui? Esse coração é o ponto que ele verifica o limite que você coloca pra ele disparar ou não o alarme. É o threshold no final das contas. Então se você olhar aqui, por exemplo, tá vendo que ficou essa paradinha aqui, mais vermelhinha e tudo mais? Então o que que é isso? Ele tá dizendo o seguinte, o valor atual é 24. Se chegar, se a média desse valor aqui, nos últimos 5 minutos, por exemplo, estiverem acima de 26, ou eu posso colocar e below 26, ou estiver nesse range etc, eu posso escolher o valor, nesse caso eu vou colocar above, ou seja, acima de 26 ele vai disparar o alarme.

**[01:37]** Nesse nosso caso, pra que a gente não fique esperando um tempão, eu vou mudar esses 5 minutos pra 1 minuto. Então o que que vai acontecer? Se no último, nessas condições, por 1 minuto ele vai avaliar se nos últimos 5 minutos esse cara aqui passou de 26. Eu vou até colocar aqui no último 1 minuto também aqui pra gente. Então a cada 1 minuto ele vai verificar por 1 minuto se nos últimos 1 minuto esse valor foi acima de 26. Se for, o que que vai acontecer? Simplesmente ele vai disparar o alarme aqui pra gente. Então, tempo aqui, alarme disparado, vou colocar aqui pra gente.

**[02:36]** E aqui se você olhar o send to, se eu tivesse outros channels, como e-mail, como Slack, etc, eu poderia adicionar, mas como o padrão nosso é o Telegram e é o único, a gente não tem nem como pra gente colocar. Se eu colocar mais aqui, eu poderia escolher outros, mas nesse caso a gente só tem o Telegram. Então agora o que que eu vou fazer? Existe uma coisa que a gente pode verificar, que é o test rule. O que que isso significa? Se eu clicar aqui, eu vejo se nesse momento, de acordo com as configurações que estão agora, se esse alarme era pra estar disparando ou não. E aqui é falso, tá vendo? Por quê? Porque o valor que a gente está colocando aqui tá fora desse range, então ele não vai disparar. Mas se eu coloco aqui, sei lá, 15, opa, 14 aqui, ele, se eu testar, ele vai mostrar, opa, tá firing, e o status do alarme fica pendente agora, porque o valor está acima do que a gente estava querendo.

**[03:41]** Legal? Então dessa forma eu consigo validar meu gráfico, validar o meu alarme, legal? Então vamos deixar assim, acima de 26, tá? Vou dar um aplicar aqui pra gente, e uma coisa que eu vou fazer agora aqui, tá? É ir na parte de alert rules, tá? O que que esse alert rules faz? Ele mostra últimos alarmes que a gente acabou colocando, tá? E somente pra você ver, eu tinha feito alguns testes antes, tá? State history, tá? Eu tinha feito alguns testes, então eu vou apagando aqui pra não atrapalhar o que a gente tinha acabado de mexer, tá? Só pra não dar nenhum rolo, porque eu testei essa parada antes, né? E se eu testo esse cara antes, aí não tem muito o que fazer, tá? Então deixa eu voltar aqui, apenas pra mudar uma configuração ou outra pra ver se ele consegue ajustar, tá? De forma geral, tá tudo ok agora. Deixa eu apagar aqui também, só pra gente não ficar, não ter nenhum problema. Um alert rules, deixa eu pegar aqui, vamos lá, é que o Grafana é maravilha, se você cria um alarme e se apaga, ele não quer largar as últimas configurações que você fez da última vez, tá? Então, isso aqui é até bom você dar uma olhada, e agora esse cara, ele tá em tese zerado, vamos apagar, vou chamar esse cara alert rules, e tá tudo ok.

**[05:33]** Então, por enquanto, conseguimos zerar, tá tudo ok agora aqui. Beleza? Isso só aconteceu porque eu já tinha criado outros alarmes pra gente testar e tudo mais, legal? Agora o que que acontece? Eu vou no nosso dashboard agora novamente, e se você olhar o dashboard, olha só que coisa interessante, né? Dessa linha vermelha pra cima, a gente sabe que o problema tá com o alarme, né? Esse negócio vai dar com problema. E da linha verde, é onde que a gente tá no nosso limite. Se você olhar aqui também, tá? A gente tem esse coraçãozinho que tá verde, ou seja, tá tudo ok. E ao mesmo tempo, esse coraçãozinho indica que a gente tá medindo isso por um alarme. A nossa ideia é, quando eu começar a acessar e esse valor aqui passar desse limite, né, por um minuto, o que que vai acontecer? Esse coraçãozinho vai ficar vermelho e a gente vai receber o disparo.

**[06:27]** Então, vamos fazer umas visitas aqui pra esses valores mudarem. Vamos lá. Tô dando umas visitadas boas aqui, tá galera? Opa, passou agora aqui do valor. Tá conseguindo perceber? Então, a gente sabe que nesse momento a coisa tá feia, né? A gente sabe que nesse momento a coisa tá feia. E a gente consegue ver que a coisa vai começar a entortar, né? A gente consegue ver que a coisa vai começar a entortar, tá? E aqui, tá, só pra você saber, é uma marcação do alarme, quando o alarme voltou ok, né?

**[07:17]** Naquele status, quando o alarme foi colocado. Então, a gente começou a usar o alarme a partir desse ponto aqui, tá? Então, vamos ver, daqui a pouquinho, quando passar um tempinho, esse cara vai ter que mudar e o alarme vai ter que ser disparado. Amarelo. Deixa eu já deixar o nosso Telegram aqui à vista. Esse aqui, inclusive, foi o último teste que eu tinha feito. Vamos ver se ele vai mandar quando ficar vermelhinho. Então, ó, se você olhar aqui, ó, foi o momento que esse cara aqui, o alarme, ficou pendente aqui pra gente. Quando a gente conseguiu passar esse valor.

**[08:05]** Ele ficou amarelinho aqui pra gente. E agora, ele vai passar mais um ciclo. E quando esse cara ficar realmente vermelho, a gente recebe a notificação. Olha só aqui, a gente acabou de ser notificado. Tempo de carregamento versus acesso aqui. O alarme disparado. Aqui tá o ok, pra gente ver. E a métrica, ele mostra de quanto que tava essa métrica. Uma coisa que eu acho muito maneira, tá? É que aqui no Telegram, não tá aparecendo nesse momento, porque ele não consegue, o Telegram não consegue fazer uma prévia do local host, tá?

**[08:58]** Mas, se você estiver rodando o seu Grafana, e o seu Grafana estiver na internet, e esse endereço estiver disponibilizado, o que vai acontecer? Você vai ver o print, o screenshot, desse gráfico aqui, ó. Deixa eu pegar aqui pra você ver. Vamos lá. Ele mostra o print desse camarada aqui. E daí fica top, porque você tá ali, você vê o print do problema que tá acontecendo ali na sua cara, e você vê que o alarme foi disparado. Jogo de bola, galera! Então a gente conseguiu ver bastante coisa de Prometheus, a gente conseguiu fazer as paradas no Grafana, a gente conseguiu realizar o alarme funcionando aí no Grafana, tá?

**[09:47]** Eu queria que você fizesse esses testes, desse uma brincadeira, desse uma brincada aí com o cara, e pelo menos agora você já tem uma boa visão geral aí sobre observabilidade, aí tanto com a parte de Elastic, mas também com Prometheus e Grafana. Maravilha, meu povo! Um grande abraço pra vocês, espero que realmente você tenha curtido aí esse módulo, um grande abraço, e a gente se vê nos próximos vídeos.

---

← [Configurando alerta no Grafana](../m03-prometheus/f309-m03-a24-configurando-alerta-no-grafana.md)
