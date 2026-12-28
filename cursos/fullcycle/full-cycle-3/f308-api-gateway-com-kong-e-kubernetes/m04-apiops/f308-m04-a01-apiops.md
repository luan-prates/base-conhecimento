---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "APIOps"
aula: 1
titulo: "APIOps"
duracao: "10:53"
status: transcrita
conteudo_id: 8681
video_id: "f5b05bd4-8aa2-41e2-adef-ee6bec68e352"
temas: []
---

# APIOps

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [APIOps](f308-m04-apiops.md)

← [Kong openid plugin](../m03-kong-kubernetes/f308-m03-a04-kong-openid-plugin.md) · [GitOps](../m04-apiops/f308-m04-a02-gitops.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente viu um pouco de como fazer as configurações do Kong lá, como que a gente pode aplicar o YAML para integrar com o Kiklow, que a gente fez algumas outras configurações de plugins, o objetivo nosso agora é trabalhar isso de maneira automatizada. É lógico que a gente consegue fazer essas configurações via linha de comando lá, a configuração é boa para a gente entender, mas a gente quer fazer isso de maneira automatizada. E como que a gente pode fazer isso de maneira automatizada? Existem alguns princípios que a gente pode seguir que facilitam a nossa vida quando a gente está pensando em trabalhar API de maneira automatizada.

**[00:49]** E um desses princípios é chamado de API Ops. Mas o que é API Ops? Vamos aqui primeiro, na definição. Na verdade é um conceito que aplica os sólidos e testados princípios de DevOps e GitOps mais para o ciclo de vida das APIs e microserviços. Na prática, a gente quando trabalha com DevOps, a gente acaba hoje, é meio que padrão, usando ciclos de GitOps também. Você acaba armazenando a configuração em algum arquivo, em algum storage, por exemplo, no caso usando o versionado, essa é a parte importante, por isso GitOps, que você armazena toda a configuração do seu ambiente dentro do Git e usa funcionários de MergeQuest para promover essas mudanças que você quer.

**[01:48]** Daqui a pouco a gente vai entrar um pouquinho mais em detalhes de GitOps, mas por enquanto vamos entender o conceito de API Ops. O API Ops, como a gente falou aqui no primeiro slide, que ele usa princípios de DevOps e GitOps para os ciclos de vida da API. Qual que é a parada? A parada é que quando a gente está pensando em fazer API, a primeira coisa que deveria vir à nossa cabeça é o design. Eu quero fazer lá o design da minha API, em geral você faz esse design usando algum modelo de você especificar o contrato, no nosso caso OpenAPI, então você está lá nessa primeira etapa aqui, design da minha API, depois você vai passar para o versionamento, depois você vai querer armazenar esse contrato em um ambiente versionado, igual a gente faz com o código fonte, e quando você quer fazer uma mudança, você vai solicitar um pull request, e nesse pull request a gente faz algumas validações, a gente pode validar o contrato, testar o contrato, depois a gente faz o merge dessas alterações e daí o ciclo de CD normal, passando por argcd e depois por cong API Git.

**[03:04]** Na prática, todo esse processo tem que ser automatizado, do início ao fim, então a gente vai usar algumas ferramentas e a gente vai ver nesse capítulo como fazer isso. Quando a gente fala de API Ops, lembra que o processo tradicional de deployment de API das empresas, é aquele que a gente já falou em alguns dos nossos modos, o tema que a gente tem aqui é o exemplo de três times, time A, time B e time C, cada um dos times tem suas práticas de API aqui, em geral tem-se um time de APIs dentro da empresa, e esses times que fazem os serviços aqui, eles solicitam para o time de APIs, revisão daquele contrato deles, daquelas APIs que eles estão produzindo.

**[04:00]** Em geral, esse time de APIs vai validar, vai olhar o contrato, vai ver se segue alguma prática, vai ver se tem teste, enfim, vai fazer algumas validações e se tudo der certo, ele vai atuar e fazer o deployment na plataforma de API, uma solução de API Management e API Gateway. Perceba que aqui a gente tem um processo um tanto quanto distribuído, porque os times aqui fazem API, o time de API que é responsável pela conformidade das APIs, ele é um time único aqui, que vai fazer o deployment da API, se tudo der certo, se tudo passou dentro das práticas desse time de API, que ele considera como boa prática, se tudo der certo, a API dos times vai para a plataforma de APIs.

**[04:52]** Aqui a gente vê alguns detalhes importantes. Primeiro, que conforme o número de times vai crescendo, esse time aqui obrigatoriamente precisa ir crescendo também para ele não se tornar gargalo, porque se não, imagina os times produzindo APIs e esse time de API aqui tendo que fazer validações das APIs de todos os times da empresa. A gente já percebe que o time de API se torna um gargalo. Além de tudo, em geral, esse processo pode ser manual, o que é um pouco ruim para garantir a estabilidade e a conformidade com os padrões. Se você não usar uma ferramenta, aí você fica susceptível a pessoa fazer a revisão da maneira correta.

**[05:40]** Então, é isso que é a maneira que algumas empresas utilizam, que a gente considera como tradicional. Quando a gente está pensando no processo de deployment de APIOps, a gente já pensa em algumas estruturas, como a gente viu nesse slide aqui, automatizadas. A gente já está pensando em querer remover o gargalo do time. Então, a gente tem a mesma figura que os times que produzem APIs, usando as práticas deles, a gente tem o time de APIs, só que o processo de revisão se torna automatizado usando ferramentas para isso. E o processo de deployment também se transforma automatizado, também usando ferramentas. Então, o grande objetivo aqui é que o time de APIs forneça ferramentas e processos para que isso aconteça de maneira automática, sem a necessidade do time de API olhar naquele código ali, naquele contrato, para ver se tudo está em conformidade.

**[06:44]** A ideia é que a gente utilize ferramentas para isso. Então, isso é um processo de APIOps. É um processo que a gente busca atender aos requisitos da empresa, no que estão em GPI. Então, aqui, no nosso caso, a gente vai validar a conformidade do padrão de contrato, a gente vai ver se tem algumas informações obrigatórias e tudo mais. Então, a gente quer garantir que o nosso API, Open API, esteja em um padrão único da empresa, para todas as APIs. A gente quer fazer também testes de contrato para garantir que ninguém mexeu na API de maneira a quebrar um contrato.

**[07:30]** Isso não é uma coisa que a gente gosta de fazer, quebrar o contrato, quebrar o nosso cliente. Então, a gente vai fazer um teste de contrato também. Mas, perceba que tudo aqui a gente está trabalhando para dar uma... A gente quer aumentar a qualidade da nossa API. A gente quer que ela saia de uma maneira uniforme para os nossos clientes, aplicando um padrão de contrato. A gente quer que o nosso cliente não tenha uma experiência ruim quando for integrar com a nossa API. Ele tenha algum comportamento que faltou um campo, por exemplo, quebrou o contrato ou mudou um header específico. A gente não quer isso. Então, a gente está trabalhando para melhorar a qualidade da nossa API.

**[08:15]** Então, quando a gente pensa em API Ops, as coisas que a gente busca é... Primeiro, a gente quer buscar a capacidade de repetição de deployments. Como eu uso o conceito de GitOps, todo momento eu coloco uma ferramenta e se eu quiser fazer o deployment novamente daquela API, eu aponto a ferramenta para a versão que eu gostaria e pronto, o meu ambiente de runtime do Cogni API Gateway vai estar configurado. Então, eu armazeno todo o estado da minha API no Git. Por isso que a gente usa a GitOps. Daqui a pouco a gente vai falar um pouco mais em detalhes. Então, eu armazeno e uso o versionamento para isso. Depois, eu acabo utilizando modelos de pull request para que as ferramentas, nesse momento, no momento que um time abra um pull request, eu coloco algumas validações desse pull request para validar a conformidade do contrato e o teste do contrato.

**[09:11]** Então, perceba que aqui eu já estou buscando qualidade. Eu estou buscando uma melhor experiência para o meu cliente final. Uma vez que esse pull request foi validado pelas ferramentas, não mais pelo time de API, a gente vai fazer o merge desse pull request e o Argon CD vai entregar isso lá no Cogni API Gateway, usando princípios de GitOps também. O Argon CD, que é o nosso GitOps Operator, a gente vai saber daqui a pouquinho um pouco mais de detalhes sobre ele. Então, perceba que o nosso objetivo aqui é fazer com que o time de API não tenha que fazer um processo repetitivo de toda vez validar o contrato, ver a conformidade, tudo certinho. A gente não quer que o time de API se gargale com isso. A gente quer que o time de API construa ferramentas que, de maneira automatizada, a gente consiga entregar a nossa API em produção.

**[10:05]** E é isso que a PayOps é entregar com qualidade e conformidade em produção. E é isso que a PayOps prega, que você faça a entrega da sua API com qualidade e estabilidade em produção, usando ferramenta que, de maneira automática, isso seja entregue em ambiente produtivo. Então, é isso que é a PayOps. Na próxima aula, a gente vai ver um pouco sobre o conceito do GitOps só para a gente conseguir fechar o ciclo e saber o que é para a gente para a gente começar a trabalhar na prática e começar a aplicar todas as nossas ferramentas para validar isso. Então, na próxima aula, a gente vai ver o GitOps.

**[10:51]** Pessoal, até lá.

---

← [Kong openid plugin](../m03-kong-kubernetes/f308-m03-a04-kong-openid-plugin.md) · [GitOps](../m04-apiops/f308-m04-a02-gitops.md) →
