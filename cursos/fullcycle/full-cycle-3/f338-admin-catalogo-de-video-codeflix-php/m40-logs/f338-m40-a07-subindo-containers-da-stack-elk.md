---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 7
titulo: "Subindo containers da stack elk"
duracao: "02:51"
status: transcrita
conteudo_id: 10369
video_id: "b07f41c9-fac3-4f1d-9c02-a29352771dab"
temas: []
---

# Subindo containers da stack elk

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Configurar o container do kibana configurar rede e armazenamento](../m40-logs/f338-m40-a06-configurar-o-container-do-kibana-configurar-rede.md) · [Receber requisições http no logstash e exibir no stdout](../m40-logs/f338-m40-a08-receber-requisicoes-http-no-logstash-e-exibir-no.md) →

## Transcrição

**[00:00]** E agora então é a hora da verdade, a gente já tem todos os nossos containers que temos aqui e vamos subir eles, ver se tem algum erro, se vai dar certinho aqui as nossas configurações. Vou dar um CTRL J para abrir o terminal, já não tem nenhum container rodando, vou dar um docker test aqui, veja que não tem nada rodando, o que é importante também para ficar mais fácil testar por enquanto aqui, vou dar um docker compose apt-v. No meu caso vai ser um pouquinho mais rápido, porque eu já tenho essas imagens baixadas, mas o seu provavelmente vai demorar um pouquinho mais. Enfim, vamos subir aqui certinho, dar um docker ps, os nossos containers rodando aqui, e eu já consigo acessar o nosso Kibana, veja que o Kibana a gente estava expondo nessa porta, então se eu acesso localhost 5601, eu já tenho acesso a ele, então deixa eu abrir aqui o Kibana para ver se realmente ele está funcionando.

**[00:51]** Vem aqui no browser, localhost 5601, está mesmo. Abriu com um delay, mas abriu os logs, veja que está rodando, deu um shutdown, é importante a gente entender porque, talvez com alguma coisa errada, tem mais logs aqui rodando, resumindo, ainda está subindo, é normal, é importante também a gente estar monitorando aqui, que eu estou vendo que meus containers estão todos em pé, isso é um bom indicativo.

**[01:39]** Então eu vou guardar um tempinho para subir todos os containers, assim que subir, eu valido de novo se já está expondo minha porta ali, ou seja, se o serviço do Kibana já está em pé. Vou atualizar aqui, já está aqui, veja que demora realmente um tempinho, não mudei nada, só estava o tempo de analisar os logs, eu já consegui ver que estava encaminhando. Veja que o Kibana já está aqui, a partir de agora eu já posso sair e fazer o que eu quiser. Por exemplo, eu já posso vir aqui e ver meus logs, posso vir na parte de observabilidade, trabalhar com minhas métricas, enfim, o céu é o limite a partir de agora. Vou terminar uma configuração que está bem crua ainda, vou diminuir um pouco o zoom aqui, vou deixar o zoom padrão, depois conforme eu vou montar os logs aqui, mostrar coisas específicas do Kibana, aí sim a gente vai monitorando aqui.

**[02:29]** Enfim, então o grande ponto é que meus três containers estão up e a partir de agora eu já posso brincar. Na próxima aula a gente vai fazer então a brincadeira legal, onde eu vou mandar dados através de regressão HTTP para o Logstash e o Logstash vai pegar esses dados e jogar na saída padrão, ou seja, vai simplesmente imprimir no terminal. Então, bora para a nossa próxima aula.

---

← [Configurar o container do kibana configurar rede e armazenamento](../m40-logs/f338-m40-a06-configurar-o-container-do-kibana-configurar-rede.md) · [Receber requisições http no logstash e exibir no stdout](../m40-logs/f338-m40-a08-receber-requisicoes-http-no-logstash-e-exibir-no.md) →
