---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Deploy do Kube-News"
aula: 5
titulo: "Deploy do Kube-News"
duracao: "07:10"
status: transcrita
conteudo_id: 691
video_id: "25189912-504e-4e89-a53f-fde0f5f95275"
temas: []
---

# Deploy do Kube-News

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Deploy do Kube-News](dp06-m07-deploy-do-kube-news.md)

← [Criação do Manifesto Kubernetes do Banco de Dados](../m07-deploy-do-kube-news/dp06-m07-a04-criacao-do-manifesto-kubernetes-do-banco-de-dados.md) · [Deploy na nuvem](../m07-deploy-do-kube-news/dp06-m07-a06-deploy-na-nuvem.md) →

## Transcrição

**[00:00]** Agora vamos criar aqui a nossa aplicação Kubinios. Para criar a aplicação Kubinios, eu vou colocar aqui tudo junto, mesmo deployment, não tem problema. É inclusive uma boa prática, colocar a solução como um todo no mesmo arquivo. E eu vou utilizar aqui a mesma estrutura de atalho que eu fiz no postgri. aqui que eu fiz no post aqui, eu vou digitar aqui o deployment do kubernetes e ele vai fazer aqui para mim a criação básica da estrutura e eu vou te ensinar aqui um outro macete tá ele vai criar aqui né um myapp e vai deixar aqui marcado todos esses carinha lá tá vendo tá tudo marcado aqui se eu digitar agora o nome como por exemplo Kub News olha lá que maneiro ele já altera tudo para mim então não preciso ir um a um para alterar ver a produtividade que você ganha com o vs code então eu quero que você pegue essa produtividade aqui também no nosso curso não quero só te ensinar o Kubernetes, quero te ensinar também a ser produtivo, produtiva, trabalhando com essa ferramenta, beleza?

**[01:13]** Então, aqui eu vou tirar o resource por enquanto também, não vou utilizar, certo? A gente vai falar sobre isso daqui a pouquinho. E aqui o container port vai ser 8080 que a porta aqui na da aplicação e a imagem eu vou utilizar aqui a imagem que eu acabei de criar então vou aqui na minha conta no meu repositório e tá aqui ó aula cubnews na então eu pego aqui copio aqui o nome da imagem e cola aqui em image coloca aqui o v1 e aí tá tudo certo beleza bom então assim como eu fiz aqui no postgri eu preciso também especificar as variáveis de ambiente então já coloca aqui o Novamente, eu vou deixar aqui no manifesto mesmo.

**[02:08]** E aí eu vou colocar name e aqui o value. No caso, eu tenho aqui no readme do projeto as variáveis de ambiente que eu tenho que especificar. Eu tenho aqui quatro variáveis que eu preciso especificar. Então, eu já coloco aqui um, dois, três, quatro. Dessa forma aqui. E aí, eu vou especificar aqui o dbDatabase, o dbUserName, certo? O dbPassword, certo? E aqui o DB host dessa forma aqui, beleza? e aí eu vou colocar os valores dos parâmetros o DB database vai ser o mesmo que está aqui no postgri no postgri DB, então eu já coloco aqui o DB username vai ser aqui o kubenews, que tá aqui na poderia ter copiado aqui de cima mesmo não tem problema a senha vai ser o PG hashtag 123 e o host que é o endereço do banco de dados na da máquina host eu vou colocar o nome do serviço naquele que vai ser o meu ponto de comunicação com pode então coloca aqui e aí beleza fiz aqui o meu de forma de conseguir já configurar tudo para ele ser executado e aqui agora em seguida eu vou expor esse cara aqui com o certo então eu venho aqui e crio o serviço utilizando aqui o autocomplete também executo ele vai botar aqui o meta data para eu definir no caso eu vou botar

**[03:55]** aqui cubnews também cubnews o selector qual o selector dele? É também aqui o kubenews, certo? E aqui na porta eu vou colocar a porta 80, né? Que é o PortBind, que eu utilizei aqui no caso a 30 mil. Eu vou adicionar aqui duas coisas. Eu vou adicionar o Type como NodePort, certo? E aqui nas portas, na porta em si, eu tenho que colocar aqui o NodePort para 30 mil.

**[04:43]** Dessa forma aqui beleza E aí que que eu vou fazer Kubectl apply-f k8s deployment executo ele vai e cria já tudo para mim no caso aqui o post que já tava né e o certo ele só criou o cubi news e aqui o serviço eu viro aqui cubicpr get pods tá lá ó criando para mim se eu pegar aqui é o serviço tá aqui ó o serviço criado não só esperar ele rodar aqui o pod do cubi news colocar aqui o pod do kubnews, já está, então agora se eu vir aqui e colocar localhost 30000 a aplicação está funcionando certo, eu venho aqui eu coloco aqui as informações salvo e aí beleza o meu deploy está feito aqui no meu ambiente kubernetes é importante entender uma coisa tá dois pontos aqui que são importantes no caso para escalar aplicação eu posso escalar aqui o cubnews na que a minha aplicação web posso criar aqui quantas réplicas eu quiser que aí vai funcionar numa boa que é o cubo ctr deixa eu alter aqui né deixa, ele vai criar as réplicas, certo?

**[06:31]** Uma boa, não tem problema. Mas o banco de dados, eu não posso criar outra réplica, porque ele vai criar outro sistema de arquivos, eu vou ter, na verdade, aqui, dois bancos de dados. Então, aqui o PostG tem que ficar com uma réplica só não é a melhor forma de fazer um deploy do banco de dados no Kubernetes a gente vai ver mais sobre isso, são tópicos futuros, tá? mas por enquanto pra gente aqui tá atendendo de boa, certo? então agora você conseguiu fazer um deploy muito mais detalhado no Kubernetes, utilizando aqui outros elementos e gerando a comunicação.

---

← [Criação do Manifesto Kubernetes do Banco de Dados](../m07-deploy-do-kube-news/dp06-m07-a04-criacao-do-manifesto-kubernetes-do-banco-de-dados.md) · [Deploy na nuvem](../m07-deploy-do-kube-news/dp06-m07-a06-deploy-na-nuvem.md) →
