---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Grafana - Visualização e Dashboards"
aula: 8
titulo: "Construindo o Painel de Erros"
duracao: "05:24"
status: transcrita
conteudo_id: 1431
video_id: "86a40916-6b11-42ce-895c-f491a0591bcf"
temas: []
---

# Construindo o Painel de Erros

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Grafana - Visualização e Dashboards](dp21-m05-grafana-visualizacao-e-dashboards.md)

← [Construindo o Painel de Tráfego](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a07-construindo-o-painel-de-trafego.md) · [Construindo o Painel de Saturação](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a09-construindo-o-painel-de-saturacao.md) →

## Transcrição

**[00:00]** Agora, vamos construir aqui o nosso painel da taxa de erro. Lembrando, o que é a minha taxa de erro? A taxa de erro é calculada com a quantidade de erros, certo? Dividido... Vou botar aqui, espera aí. Dividido pela minha quantidade total. Então, a minha QE vai ficar dessa forma aqui, certo? Eu vou ter, na verdade, duas QEs com uma divisão. Por quê? A primeira query é a query que vai filtrar as requisições com status 400 ou 500 utilizando aqui um regex. Eu até falei antes sobre você conseguir separar a taxa de erro de 400 e de 500 para você saber a quantidade de erros que acontece do sistema e da infraestrutura. Você pode fazer isso também, tá? No caso é só você acertar aqui e mudar. Você colocar aqui uma 500 eu vou colocar aqui os dois mas você pode fazer essa transformação beleza e aí o que eu vou fazer aqui eu vou utilizar esse cara com rate de cinco minutos não é para ter a taxa por segundos para ter aqui a soma também das instâncias e dos endpoints certo e aí eu vou agregar aqui ou melhor eu vou dividir pela soma do total e aí no final eu vou multiplicar aqui por 100 para que para eu fazer a conversão para percentual que normalmente taxa de erro a gente vê 10% 20% 30% e por aí vai então a query é essa aqui beleza pontos importantes utilizar aqui o operador que vai trabalhar com regex

**[01:44]** esse carinha aqui como eu disse o padrão eu coloquei como 400 e 500 mas você pode separar certo e o resultado vai ser um valor único a porcentagem de requisições com erro e aí um outro ponto importante isso aqui é muito importante porque você pode de repente achar que a query não tá funcionando Mas se não houver erro ou não houver tráfego, a divisão vai retornar esse NAM aqui. Isso é esperado e o grafana vai exibir um NoData no gouge. Então, se não aparecer nada, não quer dizer que está errado. Pode ser que você não tenha erro. E aí, putz, cara, está maravilhoso. Então, vamos lá. Mas normalmente você tem uma taxa pequena, por mais que o seu sistema esteja funcionando corretamente. Então, vamos lá. Eu vou pegar aqui essa query.

**[02:33]** E aí agora nós vamos lá para o nosso painel. E aí vou adicionar aqui visualização e vou colocar aqui a query. Don't Run Query, certo? E aí ele mostra dessa forma. Só que, como esse valor aqui vai ser um valor único, eu posso vir aqui e botar o gaucho. Dessa forma aqui. E aí, nesse caso aqui, faz sentido a gente colocar aquele limite, aquele threshold lá embaixo a gente vai botar daqui a pouquinho aí aqui ó ele mostra 16.7% vou botar aqui taxa de erro certo dessa forma aqui eu posso fazer até aqui algo bem legal ó eu tinha colocado aqui só o 400 e o 500 juntos eu posso fazer o seguinte posso até fazer uma transformação aqui ó adicionar a query e botar aqui o 500 e aí eu vou ter dois resultados beleza aqui ó vamos lá botar aqui ó 500 400 beleza e aí eu posso botar aqui a legenda customizado posso botar aqui 400 e aí aqui eu posso botar 500 dessa forma aqui executar beleza deixa eu ver aqui porque que ele não apareceu Deixa eu ver aqui... Run Query... Run Query... Deixa eu ver aqui porque ele não está aparecendo. Provavelmente... Ah! Porque não tem o erro 500. Provavelmente porque eu não tenho o erro 500. Vamos pegar aqui a Query. Aquele ponto muito importante. Deixa eu pegar aqui.

**[04:07]** Vamos ver aqui, vamos lá, eu botei aqui o Sun, vou botar aqui 400, aí 400 ele tem, 16, se eu pegar aqui 500, provavelmente ele, ah lá, não aparece. Vou fazer o seguinte, vou botar aqui 400 fixo, Aqui também não aparece. Vamos colocar aqui um 404. Assim. Olha lá. E aparece o 16. É porque eu só tenho um erro. Mas você pode fazer dessa forma aí que você vai ver que vai aparecer. Aqui no caso, eu coloquei que só tem um código de erro. Mas não tem problema, você pode colocar aí e aí você testa. E aí eu posso botar aqui o threshold, posso definir aqui, por exemplo, que, sei lá, vermelho é 20. Se bater mais que 20 é vermelho. Posso botar aqui que, sei lá, acima de 15 ele fica amarelo. E aí ele fica amarelo aqui porque já está em 16 e pouquinho, certo? Então, cara, isso aqui é importantíssimo para você colocar porque você vai ver a taxa de erro, a quantidade de erros e sucessos, a proporção de erros e sucessos que está tendo no seu sistema. Então, já colocou aqui mais um pilar, beleza? Agora, vamos fazer aqui o último, que é a saturação.

---

← [Construindo o Painel de Tráfego](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a07-construindo-o-painel-de-trafego.md) · [Construindo o Painel de Saturação](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a09-construindo-o-painel-de-saturacao.md) →
