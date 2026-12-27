---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Resposta a Incidentes"
aula: 8
titulo: "Deploy do Fault Injection MCP"
duracao: "16:47"
status: transcrita
conteudo_id: 18514
video_id: "3015091c-341b-424b-b042-f9dd950ae063"
temas: []
---

# Deploy do Fault Injection MCP

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Resposta a Incidentes](fc15-m05-resposta-a-incidentes.md)

← [Visão Geral, End-to-End, Arquitetura](../m05-resposta-a-incidentes/fc15-m05-a07-visao-geral-end-to-end-arquitetura.md) · [Introdução](../m06-encerramento/fc15-m06-a01-introducao.md) →

## Transcrição

**[00:00]** A gente volta aqui para o nosso slide, que agora a gente vai fazer de fato o deploy do nosso Fault Injection MCP. Tanto tudo atualizado lá, vamos fazer aqui o deploy do nosso Fault Injection MCP. Esse deploy, eu vou fazer ele localmente, localmente não, sem passar por pipeline nem nada, igual a gente fez a nossa stack de observabilidade aqui. Porém, a gente vai criar aqui dentro de referência, vamos renomear essa pasta de K8S? Vamos lá, K8S é observability, observability é obs, traço, web -wide. Vamos renomear ela, e a gente vai, já tem uma pastinha aqui criada com o código do nosso MCP de Fault Injection, e a gente vai colocar aqui dentro de referência a nossa Fault Injection, beleza? O que temos aqui dentro da nossa Fault Injection?

**[00:56]** Temos aqui... Dois arquivos de deploy. Dois arquivos de deploy, não. Dois arquivos de manifesto Kubernetes. Então, a gente tem aqui um deployment .yaml, que já está todo preenchido. Esse cara vai responder na porta 8000 dentro do nosso namespace de observabilidade, tá bom? Na verdade, vai responder na porta 8000, não, né? Aqui a gente tem o health dele, né? Para verificar se ele está de pé, tudo certinho. E aqui no service... ele vai deployar algumas coisas de service and account, vai colocar algumas habilidades para esse agent conseguir simular os erros dentro do Kubernetes. Então, esse cara consegue fazer algumas operações dentro do Kubernetes para quebrar o serviço, gerar erros 500 e assim por diante. Então, a gente consegue ter essa habilidade aqui nesse servidor MCP.

**[01:45]** E aqui a gente vai ter um API RBAC authorization, que vai dar liberação aqui para o service account e por fim o nosso service que de fato aqui vai responder na porta 8000, ok? Aqui o script deploy, simplesmente um ponto sh aqui que vai fazer para a gente a geração, o build e o import da imagem, então vou fazer o build desse Dockerfile aqui, vou fazer o import dela para dentro do nosso cluster e por fim vou aplicar a stack aqui. Deixa eu dar uma olhada, ele está pegando K8S, isso mesmo, scriptdir é K8S, ele vai fazer a aplicação aqui dentro do nosso Kubernetes. O nosso arquivo Dockerfile, que vai fazer aqui o update, basicamente, vai fazer a instalação do requirements, vai copiar o service .py para o ponto, vai expor a porta 8000, vai fazer um python serve .py e vai subir.

**[02:42]** O requirements, que simplesmente vai usar só o Flask MCP, e aqui a gente tem todo, todo o serviço pronto. O nosso MCP aqui prontinho para funcionar. Então aqui eu removo fault e aqui o inject fault para a gente conseguir quebrar as coisas lá dentro do Kubernetes. Quebrar para fins de teste. Então esse cara aqui é só para a gente conseguir fazer alguns testes. Então basicamente você vai dar um MCP .run transporte stream.http na porta no roast 000000 na porta 8000, que a gente vai rodar esse carinha aqui, ok? Então vamos lá, vamos rodar nosso script aqui, terminal, novo terminal, observability, então a gente vai dar um ponto barra, referência, fault, injection, deploy.sh. Vamos testar, está importando, está fazendo o build da imagem.

**[03:42]** e ele deu um problema, vamos descobrir o que que tem de problema aqui requirement copy requirement.txt, ele não conseguiu copiar o arquivo e não conseguiu copiar aqui debaixo apt-get copy, ele deu um problema no copy, vamos olhar aqui o nosso talker file de novo copy requirement.txt então vamos dar um .requirement.txt aqui e vamos dar um .requirement.py aqui. Vamos dar um clear aqui e vamos tentar rodar de novo. Clear. Vamos tentar rodar de novo. Ok. Temos um novo problema.

**[04:30]** Ele conseguiu copiar o requirement agora. Funcionou. Conseguiu instalar, inclusive. Só que esse cara aqui não conseguiu copiar, que é o server.py. Virou para ponto. Vamos ver. Toquei. Deixa eu entender o que está acontecendo. Vamos salvar aqui de novo. É isso aí. Ao vivo dá problema mesmo. Vamos testar. Não está conseguindo copiar nem expor a porta 8000 aqui. Porque ele está parando na parte de copy. Vamos ver aqui o problema. Vamos dar uma olhada aqui no deploy.sh. Quando ele faz o build, tem o "-t", que eu vou dar o nome. Lasted, aponto o arquivo, Dockerfile, e passo mais uma variável, que é o scriptd. Ah, ele está dando um ponto, ponto aqui.

**[05:22]** Esse ponto, ponto está voltando na pasta anterior. Acredito que é isso. Vamos testar. Fechar. Aqui a gente tem um ponto barra. Acredito que nem vai precisar do ponto barra aqui mais, porque agora ele vai trabalhar na pasta certinha. Vamos dar um clear aqui e vamos fazer o deploy de novo. Ó, conseguiu fazer, fez a instalação, aí ó, conseguiu. Agora, a partir desse momento, a gente já tem as imagens criadas lá dentro do nosso K3D, ok? Vamos olhar dentro do nosso K3D. A gente tem as imagens aqui. Na verdade, eu quero o namespace, as imagens não, né? Quero o namespace aqui.

**[06:12]** Namespace, open web UI. E ele criou o deployment. Vamos ver o comando que a gente fez aqui. Ele aplicou o K8S aqui. Scriptdir K8S. Em teoria, era para ter aplicado. Deployment criado. Está tudo criado. Create inspection. Tudo criado. Vamos ver aqui porque ele não subiu. Deploy. Engfusing. Eu estou no namespace certo. Estou. Open UI. Está aqui. Vamos ver aqui o namespace. Observability. Ah, aqui, ó. Estamos no namespace errado.

**[07:01]** Ele está criando dentro de observability aqui. Criou, mas está com algum problema. Estou tomando um 404 aqui, not found. Então, acaba que ele não consegue entender que o serviço está de pé. Tá bom? Então, esse problema aqui é simples de resolver. Inclusive o Kubernetes acabou de derrubar ele porque ele não conseguiu fazer o health check. Então vamos fazer um ajuste aqui dentro do nosso server .py. A gente vai adicionar aqui dentro um comando que além de subir esse mcp run transporte aqui, a gente vai subir uma rota de HTTP onde a gente consegue fazer o health.

**[07:51]** um transporte stream HTTP. Ele vai ser só um HTTP simples para ele fazer um health check ali. Vamos fazer isso aqui dentro do nosso serviço aqui agora. Aqui vai ser uma rota simples que a gente vai adicionar somente um HTTP aqui. Então vamos lá no início do código. Vamos dar aqui um from start start starlet .response import jsonResponse ok?

**[08:44]** só para a gente conseguir usar um jsonResponse aqui porque ele é um pouquinho diferente aqui do nosso do nosso resposta de mvcp Tá bom? Então a gente vai importar isso aqui pra gente conseguir dar um JSON response. E aqui logo no início mesmo, vamos tirar em cima do MCP, da primeira MCP tool aqui, a gente vai dar um arroba MCP ponto custom custom route a gente vai colocar um entre aspas aqui um barra health vamos pegar certinho como que ele tá fazendo um health check aqui. No deployment, a gente vai fazer um barra health aqui. Vamos fazer um barra health.

**[09:33]** E ele vai ser do tipo method. O tipo dele vai ser igual a um get aqui. Um get. Vamos fechar aqui o parêntese. Basicamente, ele vai ser um async. Async. Async. Async. Def. Vai ser aqui uma função que vai se chamar health check. A gente vai chamar ela aqui de request.

**[10:28]** Ok? Dois pontos. E a gente vai fazer só um return simples aqui. Return. E a gente vai pegar aquele JSON response que a gente criou. Vai abrir aqui. Abre e fecha parênteses. E a gente vai retornar somente um status aqui. Status, dois pontos, health, string health, é isso mesmo? Health, é isso mesmo, correto. Status health, vírgula, service, ficou sem aspas duplas, service, dois pontos, mcp. MCP, vamos pegar O nome do nosso MCP aqui, a gente tem o nome dele, Fault Injection MCP.

**[11:34]** Ok, temos aqui um retorno. Lembrando que tudo isso aqui é entre chaves, a gente fazer um JSON aqui. Ok? Temos aqui a nossa rota de health check já. Precisamos disso para quê? Para o nosso Kubernetes não matar o nosso pod. Então ele vai lá e fica fazendo um health check desse cara e não vai matar o nosso pod, tá bom? Então vamos criar aqui uma nova imagem. Vamos dar um clear aqui e vamos aqui fazer uma criação da nova imagem. Então ponto barra referente Fault Injection deploy ponto sh. Vamos fazer aqui e subir. Vamos ver se vai dar tudo certo.

**[12:20]** Espero que eu tenha digitado aqui o código certinho. Feito aqui, né? Já subiu o MCP. Vamos ver lá dentro do nosso Kubernetes o que a gente tem. Vamos matar esse cara aqui e subir de novo. Ó, tudo running. Opa, no modeling. State let response. Ah, a gente tem que fazer aqui uma... instalar esse statlet aqui. Então, vamos fazer um pip lá, vamos colocar nas nossas variáveis de requirements lá, esse statlet aqui. Statlet, na verdade. Vamos lá nas nossas variáveis de ambiente, e vamos, variáveis de ambiente não, do nosso requirements adicionar isso.

**[13:08]** Voltamos aqui no projeto, viemos aqui em requirements, vamos colocar aqui o statlet, igual, vamos ver qual que a gente está usando. Pip 3 list, a gente está usando aqui, o STANET0413, só para a gente manter a compatibilidade. Vamos colocar aqui, salvar, salvar aqui. Vamos de novo, fazer um novo deploy. Direction, SH. Ok, tivemos um problema. Ah, tivemos um problema aqui para instalar. Ah, igual, igual, coloquei errado. Igual, igual.

**[13:55]** Boa. Agora sim, vamos lá. Problemas ao vivo, no meio da demo, acontecem nas melhores famílias. A gente vai fazendo os debugs e vai fazendo os ajustes aqui conforme a gente vai evoluindo. Feito isso, está criando a imagem, fazendo a importação da imagem lá dentro do Kubernetes e agora rodando o deploy. Feito isso, vamos lá olhar nosso sistema. Vou dar aqui um restart. Vamos criar, criou aqui. E ainda não deu. Vamos ver o porquê. NoModuleStart.Response. NoModuleNotFound.

**[14:43]** Ok. Ainda temos um problema. Por que ele não instalou o módulo agora? Deixa eu ver aqui. Deploy. Vamos deletar esse deploy. Vamos lá. Pode. Beleza. Deploy. Deploy. Start. Ok, temos aqui. Vou fazer um teste aqui. From standard .response import JSON response. Tá tudo certinho aqui. O que ele não encontrou? Boa pergunta. Vamos tentar fazer aqui de novo. Um novo deploy. Ele está fazendo lá o deploy da laced, né?

**[15:35]** Ok, laced. Importou. Vamos ver se vai subir. Ah, ainda com problema. Vou investigar esse problema aqui e já retorno para entender por que está acontecendo e já retorno com a solução para mostrar para vocês. Pessoal, investigando aqui, consegui achar o problema. E para quem é desenvolvedor e programador, sabe que o problema mora naquele ponto e vírgula que falta no final do código. Então, o que eu notei aqui? Olhando certinho a documentação aqui de como criar esse... Esse custom route aqui. Eu notei que aqui não é response. É responses.

**[16:21]** Então, errei nessa parte. Então vamos compilar de novo aqui. E vamos... E vamos subir uma nova imagem. Então, referência aqui. MCP injection deploy. Mesma coisa. Gerar uma nova imagem. E vamos copiar o nosso cara novo lá. Nosso server. E está feito.

---

← [Visão Geral, End-to-End, Arquitetura](../m05-resposta-a-incidentes/fc15-m05-a07-visao-geral-end-to-end-arquitetura.md) · [Introdução](../m06-encerramento/fc15-m06-a01-introducao.md) →
