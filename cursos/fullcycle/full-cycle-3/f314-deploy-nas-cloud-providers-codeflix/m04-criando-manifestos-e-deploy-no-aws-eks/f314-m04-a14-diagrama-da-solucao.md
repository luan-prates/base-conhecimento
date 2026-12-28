---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Criando manifestos e Deploy no AWS EKS"
aula: 14
titulo: "Diagrama da Solução"
duracao: "06:49"
status: transcrita
conteudo_id: 14970
video_id: "e4c638f3-db19-476c-9c6c-ad63b47a9271"
temas: []
---

# Diagrama da Solução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Criando manifestos e Deploy no AWS EKS](f314-m04-criando-manifestos-e-deploy-no-aws-eks.md)

← [Criando o ingress ALB](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a13-criando-o-ingress-alb.md) · [Criando deployment do mysql](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a15-criando-deployment-do-mysql.md) →

## Transcrição

**[00:00]** Pessoal, antes de nós criarmos os nossos manifestos, eu gostaria de repassar aqui com vocês a nossa solução. Então, eu criei um diagrama que mostra os componentes da nossa aplicação e mostra também como eles se comunicam. Dessa forma, nós vamos entender as relações de dependência entre cada um desses componentes e vamos definir aqui também a ordem da criação desses recursos, tá bom? Nós temos esse container aqui que delimita o nosso cluster e aqui dentro o primeiro componente que eu gostaria de ressaltar é o nosso banco de dados, tá? Você pode observar que nós não temos nenhuma seta que sai do banco de dados e se liga a um outro componente, tá? Nós temos somente essas duas setas aqui que saem desses outros recursos e se ligam ao MySQL, o que quer dizer que esses e se ligam ao MySQL. O que quer dizer que esses dois recursos dependem do MySQL, mas o MySQL não tem nenhuma outra dependência.

**[00:53]** Então, nós subiremos primeiro o nosso banco de dados. Nós temos também o ReptMQ, assim como o MySQL, não tem nenhuma dependência. Nós temos aqui um outro componente que depende do ReptMQ, porém ele não depende de nenhum outro. Então, primeiro nós subiremos o banco de dados no MySQL, e então subiremos o ReptMQ. Em seguida nós podemos subir o Key Cloak, porque o Key Cloak depende do MySQL, ele precisa que o MySQL esteja de pé, para que então o deploy do Key Cloak aconteça com sucesso, beleza? Todas as informações do Key Cloak serão salvas nesse banco de dados que nós iremos definir. Em seguida, nós podemos subir o nosso microserviço, o admin do catálogo de vídeos, porque vocês podem observar que nós temos essas três dependências, o WrappedMQ, o MySQL e o Key Cloak. Agora que nós já temos esses componentes, agora nós podemos subir o admin do catálogo de vídeos sem nenhum problema.

**[01:44]** Certo? Tendo aqui o nosso back-end, nós iremos subir a nossa Elastic Stack, que é composta pelo Filebits, Elasticsearch e Kibana. O Filebits é responsável por coletar todos os logs do admin do catálogo de vídeos e em seguida enviar esses logs para o Elasticsearch. Então, para nós termos o Filebits, nós precisamos ter o Elasticsearch. Para nós visualizarmos os logs na nossa aplicação, nós vamos utilizar o Kibana que lê esses dados do Elasticsearch, que carrega os logs a partir do Elasticsearch. Bom, depois de nós termos a Elasticstack já definida, nós teremos o nosso backend já completo, todas as dependências, todos os recursos, todos os componentes já estarão no nosso cluster. Então, nós podemos partir para o front-end, tá?

**[02:30]** Front-end, muito simples, é a nossa aplicação em React. Nós vamos subir no nosso cluster também. E uma vez que o front-end esteja ali, beleza, nós já temos o admin do catálogo de vídeos, tá? E aí você pode se perguntar, bom, mas nós temos outros microserviços também, nós não vamos subir? Bom, nós resolvemos não mostrar aqui, não subir os outros microserviços, porque seria muito repetitivo, tá? Então, basicamente, os componentes que nós temos aqui são utilizados também nos outros microserviços, basta aplicar a mesma lógica para subir os demais microserviços, tá? Então, já aplicar a mesma lógica para subir os demais microserviços tá então já é muita coisa vocês eram que é um conteúdo bastante denso que tem muita informação nesse conteúdo então nós resolvemos focar aqui no admin do catálogo de vídeos que já mostra basicamente tudo aquilo que nós precisamos de forma conceitual e prática também para subir os demais microserviços Beleza então eu já deixo aqui também esse disclaimer, como eu já mencionei, é um conteúdo muito denso, nós vamos escrever muitos manifestos, então não preocupe em decorar, não faz sentido decorar, até porque eu vou mostrar para vocês onde vocês conseguem buscar as informações necessárias para se aprofundarem, então nós veremos aqui, por exemplo, para subir o Keycloak, que nós temos os Operators, nós temos aqui o Operator do Key Cloak, que nos permite subir todos os componentes relacionados ao Key Cloak de uma forma bem simples, que também nos permite importar um Realm para o Key Cloak e que nos ajuda no gerenciamento, mas existem muitas opções dentro desse Operator, existem muitas formas de customizar.

**[04:06]** Não tem como eu mostrar tudo para vocês, mas eu vou mostrar a documentação. Eu vou mostrar ali a lógica por trás desse Operator e a partir do exemplo que eu vou dar, você consegue ir customizando para atender a sua necessidade. Então, foque na lógica, foque ali no conceito que eu estou mostrando, leia a documentação que vai ser essencial, e assim você vai conseguir utilizar qualquer operator, qualquer outra tecnologia, tá bom? Então, disclaimer feito, nós passamos aqui para a última parte da nossa solução, que é a parte do Application Load Balancer, tá? Nós precisamos, de alguma forma, acessar a partir da internet, acessar fora do cluster, alguns dos nossos recursos, tá? Nós precisamos de alguma forma acessar a partir da internet, acessar fora do cluster alguns dos nossos recursos, tá? E quais são esses recursos? Nós precisamos acessar o Key Clock porque através dele que nós realizamos o processo de autenticação, então o usuário ele faz o login acessando o Key Clock, o HTML, o CSS, tudo que o usuário acessa no processo de autenticação vem do Key Cloak, tá?

**[05:06]** Então é por isso, inclusive, que eu coloquei essas rotas aqui. Então nós vamos definir no nosso application load balancer, rotas que quando elas tiverem o prefixo de realms, admin ou resources, vão direcionar para Key Cloak, tá? Realms é para o processo de fato de autenticação, admin é para nós acessarmos o console do Keycloak Para realizar tarefas administrativas E Resources é a parte de arquivos estáticos Então arquivos HTML, arquivos CSS e assim por diante Eles estão aqui nesse path de Resources Nós teremos também que acessar o nosso Backend evidentemente Então na verdade quando nós acessar o nosso back-end, evidentemente, tá? Então, na verdade, quando nós acessarmos o front-end, o front-end faz chamadas ao back-end, é por isso que o back-end precisa estar exposto também, e nós vamos expor as rotas do back-end a partir da rota API.

**[05:57]** E as demais rotas, quando elas não derem match com essas rotas que nós já mencionamos aqui, essas quatro rotas, elas serão direcionadas ao front-end. Perfeito? Esse application load balancer, ele será controlado por um ingress aqui no nosso cluster. Eu não coloquei esse ingress, mas nós teremos esse ingress que será responsável por controlar desde o provisionamento, atualização e exclusão do nosso load balancer, certo? Depois disso, nós iremos também definir ali um projeto em terraform para subir toda a infraestrutura que nós precisamos para também fazer o deployment de todos os nossos componentes aqui no Kubernetes. E finalmente, nós teremos também o nosso workflow de CI e CD lá no GitHub Actions.

**[06:43]** Beleza? Então, temos aí muito trabalho pela frente. Eu espero que você esteja animado. Vejo você na nossa próxima

---

← [Criando o ingress ALB](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a13-criando-o-ingress-alb.md) · [Criando deployment do mysql](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a15-criando-deployment-do-mysql.md) →
