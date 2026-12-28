---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 12
titulo: "Pipeline de Eval de Prompt pt2"
duracao: "13:03"
status: transcrita
conteudo_id: 18508
video_id: "acce8c0b-9335-4493-b8f9-f3051459c1e4"
temas: []
---

# Pipeline de Eval de Prompt pt2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Pipeline de Eval de Prompt pt1](../m03-ci-cd-seguranca/fc15-m03-a11-pipeline-de-eval-de-prompt-pt1.md) · [Introdução](../m04-monitoramento-observabilidade/fc15-m04-a01-introducao.md) →

## Transcrição

**[00:00]** Ok, ok, é foi. Agora ele está fazendo aqui a parte da avaliação mesmo. Se vocês notarem aqui dentro do nosso LLM Studio, ele está chamando várias LLMs aqui para fazer essa avaliação. Então vamos esperar ele terminar essa avaliação para me dar o resultado final aqui. Basicamente, ele está mandando aqueles inputs, recebendo o output com o formato de JSON e vendo se a classificação vai bater com o que a gente já sabe a classificação daqueles exemplos que a gente está mandando. Então a gente sabe que o exemplo lá, a classificação é P1. Se o LLM retornar algo diferente disso, aquele prompt parece que está meio zoado ali, não está legal.

**[00:47]** Então a gente consegue avaliar vários casos ali e evitar que um prompt seja mudado e pare de atender esses exemplos que a gente colocou. Se parar de atender esses exemplos, pode ser um problema. Porque pode ser que outras coisas venham e a gente não consiga avaliar de maneira mais assertiva a parte de segurança aí. Então, aqui a gente viu que, por exemplo, vamos dar um exemplo aqui. Vamos pegar o primeiro ali em cima. CVE, alguma coisa, X e Utils, Backdoor, Compressor e assim por diante. A gente ganhou um pass aqui, um summary, a gente passou esse summary para ele. Faz de crítica um potencial RCR remoto.

**[01:33]** A gente conseguiu ver que o ID está aqui e a severidade dele é P1. Legal, a gente espera lá no nosso EVOL, vamos voltar aqui no nosso EVOL. A gente sumiu a tela, apareceu. Aqui no nosso EVOL, a gente espera que esse primeiro seja um P1 e que ele inclui a CVE. Que aqui a CVE é a circulação desse cara que mostra esse problema, né? O circular desse cara que mostra esse problema. A gente, nesse segundo aqui, a gente espera um P1 e espera que o componente tenha um config .py. Vamos ver lá. Ele tem um P1 e aqui tem três pontinhos, porque não mostrou o resto. Mas aqui provavelmente como ele passou. Tem um config .py. E assim por diante.

**[02:19]** Então ele vai avaliar cada caso ali e vai me falar se passou ou não passou. No nosso caso aqui tem 21 casos que passaram. Ele fez 21 testes aqui. Legal? Ele deve estar rodando o resto das pipelines ali. Vamos ver? Já terminou de rodar. Já fez a avaliação aqui de segurança. Se vocês notarem, a avaliação de segurança aconteceu de maneira... normal aqui, conseguiu os resultados do driven, fez a execução e tudo mais. Ok? Depois disso, vamos fazer um teste aqui, vamos pegar aqui no nosso código, vamos pegar algum cara aqui que vai... Vamos pegar esse primeiro, que a gente sabe que ele é uma CVE -P1, e vamos trocar ele, imagine que agora ele virou uma CVE -P3, ou melhor.

**[03:10]** Vamos mudar aqui embaixo. Vamos mudar o prompt. Vamos mudar alguma coisa aqui no prompt. Vamos ver o que a gente pode mudar. Serviços públicos, eu exposto VPN, alguma coisa. Vamos... P1 é crítico, P2 é high, P3 é isso aqui. Severidade P1, P2, P3. Componente afetado, recomendação. Deixa eu ver o que a gente pode mudar aqui. Ok, a gente pode mudar o seguinte. Vamos remover esse P1 aqui. Removei o nosso System Prompt. Removei o P1 aqui. Então, isso aqui pode ser um problema.

**[03:59]** Alguém foi lá e removeu esse P1. Legal? Então, vamos fazer aqui um novo git add ponto. Um novo git commit. E no fim aqui, a gente vai fazer o git push. Quando a gente faz isso, a gente vai atualizar lá o pull request. Deixa eu pegar aqui o pull request. Atualizou o pull request, ele vai subir mais duas novas pipelines aqui. Uma de prompt e eval. Vamos ver se ele está rodando. Não, não está rodando não. O de segurança começou a rodar primeiro. A pipeline de segurança aqui. Então eu vou dar um pause aqui, esperar essa pipeline rodar e já volto com vocês em seguida. Ok, voltando aqui, a pipeline de segurança terminou de rodar e agora a gente já está rodando a pipeline de EVOL aqui de novo.

**[04:52]** Lembrando que a gente tirou lá da pipeline, lá do prompt, a gente tirou o P1. Então, em teoria, quando ele fizer aqui os casos de teste, ele não vai conseguir classificar mais. Se a gente tirou, ele vai dar algumas falhas aqui na classificação, porque a IA não vai ter essa informação lá mais no sistema para fazer a classificação correta. Vamos ver se ele está rodando aqui. Está rodando, está fazendo as chamadas aqui dentro do nosso LM Studio. A gente consegue ver as chamadas sendo feitas aqui. Vamos esperar um pouquinho para ele dar essa classificação para a gente validar se de fato aquela mudança que a gente fez no prompt pode interferir em alguma coisa aqui no nosso retorno. Vou guardar uns minutinhos aqui.

**[05:39]** Ok, está processando. Vamos ver ele processando aqui enquanto isso. Ok, já foram 16, tá? 16 testes e completou. Agora a gente teve alguns problemas aqui. Vamos ver o que a gente teve. Aqui, teve uma falha. Ele conseguiu achar uma falha aqui. Vamos dar um CTRL F aqui. E achar esse fail. Aqui ele classificou como P1 ainda. Sim, ele classificou como P1. Mas tudo bem. Provavelmente tem outras referências de P1 dentro do prompt.

**[06:27]** Então ele conseguiu ainda classificar. Se ele tirar as referências, ele vai dar algum problema. Mas agora a gente teve uma falha. A gente teve uma falha aqui que é o summary, variabilidade etc. A gente passou isso aqui e ele agora conseguiu ter essa falha, conseguiu gerar essa falha aqui, o que atrapalhou os nossos testes e parou aqui o nosso processo. Então, esse cara a gente vai conseguir fazer avaliações de mudanças de prompt que podem... de processos, de agentes que a gente usa, que podem vir a gerar falha, talvez de segurança, que é o nosso caso. Que a gente tem um prompt de um agent de segurança, que se ele for alterado, a gente pode ter problemas aqui na nossa pipeline de security agent, que faz a avaliação da saída do SonarQube, mais o Trivy lá. Então a gente pode ter esses probleminhas aí.

**[07:24]** Vamos voltar ao prompt original aqui. Então, a intenção é a seguinte, aqui está tudo dentro do mesmo projeto, mas se for o caso, talvez faça sentido criar um repositório mesmo de prompts, e esse repositório vai ser usado para versionar todos os prompts que você tem, de todos os entes que você tem no seu ambiente. Então você cria o prompt, cria as avaliações para ele e cria a configuração do prompt full para ele. Toda vez que ele for alterado, a gente vai conseguir ver essa alteração e se os casos de teste que passarem por ele falharem, a gente vai ver que aquele prompt foi alterado para uma coisa pior do que estava.

**[08:16]** Então o prompt tem sempre que evoluir. Então, é sempre bom a gente versionar ele ali no Git para que, se der algum problema, a gente consiga fazer um rollback rápido e a gente consiga fazer tudo isso. Legal, pessoal? Então, essa foi a parte aqui de prompt. A intenção aqui é mostrar para vocês que a gente consegue colocar também o versionamento de prompt através do Git. Então, a gente consegue versionar, administrar todos os prompts dos nossos agents e sistemas que a gente usa com o Directive AI. E dentro do Git a gente consegue acionar pipelines para validar se essas mudanças dentro dos prompts fazem sentido para os nossos casos aqui. Então, basicamente a gente conseguiu, no final, construir as três pipelines, três workflows aqui.

**[09:05]** Um de deploy de pipeline, o outro que é o deploy da security pipeline, onde a gente avalia o retorno do SonarQube mais o Trivy, com o agent de AI e um que a gente vai avaliar o prompt daquele agent de AI. Então a gente consegue avaliar de ponta a ponta toda a parte de segurança do nosso ambiente, tudo de maneira automatizada usando o GitHub Actions. Legal? Isso a gente consegue ver o poder de uso do GitHub Actions. E a gente pode fazer orquestrações de vários serviços, porque a gente tem várias possibilidades de serviços aí que podem ser integrados com GitHub Actions, ok?

**[09:53]** Então, o que fizemos aqui hoje, né? A gente gerou uma pipeline de deploy via prompt, validamos com o ActionLint, construímos os agents de segurança, que vão priorizar por brush arrays ali, que basicamente é o P1, P2, P3, que a gente consegue priorizar quais são as falhas críticas que têm naquele código, ok? A gente mapeou aqui os ataques to play chain e mitigações para esses ataques. Implementamos um Evolgate aqui, que faz a avaliação dos prompts dos nossos agents de maneira automatizada e de maneira que a gente consegue versionar esses prompts. E criamos, no final, essas três pipelines. que elas se complementam aí. Então a primeira faz o deploy, a segunda avalia a segurança daquele deploy, se de fato aquele código é seguro, se aquelas lips não têm nenhuma possibilidade de ataque e assim por diante.

**[10:50]** E o último vai avaliar o agent que faz a avaliação da segurança. Avaliar o agent não, né? Avaliar o prompt do agent que faz a avaliação de segurança, fazendo testes em cima deles, que é justamente o LLM as the Doodle. que é um modelo LLM avaliando prompts de outros modelos, de outros agents. Então, é exatamente isso que a gente conseguiu fazer aqui, tudo via pipeline, tudo via um workflow automatizado. Combinado? Então, aqui a gente está encerrando o módulo 2. Espero que vocês tenham gostado do conteúdo, espero que seja proveitoso para vocês.

**[11:36]** E no próximo módulo, a gente vai falar um pouco mais de observabilidade com Generative AI. Então a gente vai falar um pouco de SLI e SLO com a ajuda de AI. A gente vai falar do For Golden Sinners, que é um dos mantras de SRE e DevOps. Vamos fazer uma instrumentação usando OpenTelemetry via Prompt. Então a gente vai usar via AI, a gente vai construir toda a parte de instrumentação do nosso serviço. Usamos as principais ferramentas do mercado, utilizando as principais ferramentas do mercado, que é Prometheus, Grafana, Loki, Lake Fuse para avaliação de modelos, para a gente conseguir ver os prompts que estão chegando, avaliar também o que está vindo, etc. E fazer o troubleshooting da nossa aplicação, usando linguagem natural. Então, a gente pode conversar com os nossos deploys, conversar com os serviços nossos, usando linguagem natural, com o MCP. Então, o MCP vai ser o braço que vai buscar as informações de dentro dos servidores para trazer para a gente, para a gente usar AI com base nas informações que o MCP retornar.

**[12:54]** Então, pessoal, é isso. Nos vemos aí no módulo 3. Espero que vocês tenham curtido. Um abraço e até a próxima.

---

← [Pipeline de Eval de Prompt pt1](../m03-ci-cd-seguranca/fc15-m03-a11-pipeline-de-eval-de-prompt-pt1.md) · [Introdução](../m04-monitoramento-observabilidade/fc15-m04-a01-introducao.md) →
