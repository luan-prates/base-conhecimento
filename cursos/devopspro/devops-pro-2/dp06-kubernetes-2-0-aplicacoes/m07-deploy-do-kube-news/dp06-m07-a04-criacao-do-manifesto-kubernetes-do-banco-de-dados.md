---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Deploy do Kube-News"
aula: 4
titulo: "Criação do Manifesto Kubernetes do Banco de Dados"
duracao: "09:35"
status: transcrita
conteudo_id: 690
video_id: "916ac770-abe1-45e9-9a3e-57d7fa31a2f5"
temas: []
---

# Criação do Manifesto Kubernetes do Banco de Dados

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Deploy do Kube-News](dp06-m07-deploy-do-kube-news.md)

← [Criação do Cluster Kubernetes](../m07-deploy-do-kube-news/dp06-m07-a03-criacao-do-cluster-kubernetes.md) · [Deploy do Kube-News](../m07-deploy-do-kube-news/dp06-m07-a05-deploy-do-kube-news.md) →

## Transcrição

**[00:00]** Beleza, aqui ó, terminou de criar o Cluster Kubernetes. Se eu vir aqui e executar kubectl get nodes, tá lá ó, o Cluster Kubernetes criado com 3 control planes, 3 worker nodes. Então, beleza. Novamente, pode utilizar qualquer Cluster Kubernetes aí que você esteja usando, tá? que você esteja usando tá então agora eu vou abrir aqui o vs code e a gente vai começar a criar aqui o manifesto ou melhor os manifestos para rodar no kubernetes primeira coisa que eu vou fazer é criar o nosso banco de dados eu preciso ter o post do isql para rodar a aplicação e aqui ele vai rodar dentro do kubernetes também e a poderia ser fora do cluster Kubernetes e tal poderia a gente vai fazer isso também mais para frente mas por enquanto vamos rodar tudo aqui 100% em container certo então eu vou fazer o seguinte eu vou criar aqui deixa eu criar aqui via linha de comando para ficar melhor eu vou criar aqui um diretório K8S, onde eu vou botar os arquivos do Kubernetes, ou melhor, o arquivo do Kubernetes, que eu vou criar um só, e eu vou botar aqui, para criar, deixa eu criar aqui mesmo, o nosso arquivo de deployment, que vai ser o deployment.yaml, o deployment, se não tem problema, deixa eu acertar aqui, mas o nome do arquivo não importa.

**[01:27]** Então, ok, criei aqui o meu arquivo, agora vamos começar a criar o manifesto do Kubernetes para a gente rodar aqui a nossa aplicação. Para facilitar, a gente já criou aqui alguns arquivos de manifesto então para facilitar um pouco a criação da estrutura eu vou fazer o seguinte estou utilizando aqui a extensão do kubernetes então eu vou escrever aqui depoiment vou dar enter vai criar uma estrutura base aqui para mim certo então eu vou só botar aqui o nome né que vai ser postgri SQL vou colocar aqui também no match labels nas labels colocar aqui no nome do container aqui por enquanto eu vou apagar porque ainda não falei sobre isso e aqui o container porte vai ser a porta do nosso postgreSQL que no caso é a 5 4 3 2 ok vai ser esse carinha aqui e agora tem um ponto muito importante além da imagem que eu tenho que especificar aqui que eu vou colocar o postgreS e eu vou botar aqui a versão 15.0 do postgri-sql, mas além aqui da imagem, que eu preciso definir aqui, eu também preciso definir as configurações do banco de dados, eu preciso definir as variáveis de ambiente do banco de dados. A gente já fez isso lá nas aulas de doc agora a gente precisa fazer

**[03:08]** aqui e você já sabe como fazer na que é na quando a gente declara aqui com o env os environment as variáveis de ambiente certo bom então eu vou botar aqui na botar aqui o name certo? da variável e aí, pra saber corretamente quais são as variáveis como é que eu faço? a gente já viu isso na aula de Docker mas vamos recapitular eu posso vir aqui na própria documentação da imagem opa é isso mesmo? post gree, eu botei errado? ah, tem um r aqui botei aqui um r faz certo que dá certo mas aqui na documentação eu tenho o nome aqui das variáveis de ambiente no caso aqui eu vou botar postgri password e aí eu vou botar aqui também o value, que no caso vai ser o valor, aqui eu vou botar pra esse cara pg hashtag 123 certo? e eu vou pegar aqui as outras variáveis, deixa eu copiar e colar aqui a estrutura no caso são três variáveis, então vou botar aqui as três certo e aí é só preencher aqui o valor. Pô Fabrício mas você não vai utilizar config map não vai utilizar o secret não nesse momento aqui não vou criar aqui com o manifesto mesmo aqui direto certo então vou colocar aqui o post

**[04:49]** user no caso eu vou botar aqui o kubnews certo vou colocar aqui também o nome do banco kubnews também e aí beleza criei aqui o meu deployment certo aqui vou fazer a mesma coisa com o service agora para criar o meu service criando aqui com autocomplete novamente como é que eu fiz isso extensão do kubernetes na instalada se eu colocar aqui service ele já faz o autocomplete para mim então pego aqui postgreSQL beleza aqui eu vou botar só o nome e aqui o app postgreSQL também e aqui na porta eu vou botar também a 5 4 3 2 na igualzinho aqui em cima 5 432 target porte 5 432 não preciso colocar nome não preciso colocar o protocolo porque vai ser o default vou utilizar aqui o tcp beleza bom legal então consegui aqui fazer o meu deployment na do da aplicação ou melhor do meu postgre sql utilizando aqui a versão 15 novamente ignora aqui por enquanto esse alerta vamos ver se esse cara aqui para rodi aqui ele vai criar kubectl get pod ele vai começar a criar

**[06:34]** aqui para mim e para gente testar que que eu vou fazer aqui eu vou fazer umairro certo vou fazer um porte ford na com o meu férvio se ou com pode não é que eu posso fazer aqui tanto com pode quanto com o serviço não criei aqui o posto e também o serviço no caso aqui ele vai ser mesmo do tipo cluster IP porque eu não vou acessar esse cara externamente, então tá tudo certo, beleza? Mas eu quero testar ele, eu quero ver se o banco tá realmente rodando, se ele criou aqui o banco corretamente, se ele criou aqui com a senha correta, com o usuário, com o DB, se tá tudo funcionando corretamente.

**[07:28]** tá tudo funcionando corretamente então eu vou utilizar aqui né o CTL porte Ford não é para fazer o redirecionamento da minha porta da máquina local com a porta do pode ou do serviço na verdade a gente vai utilizar aqui o certo faz mais sentido então já copia aqui né serve se postgre sql e aí eu vou utilizar aqui 5 4 3 2 5 4 3 2 na para ficar padrão na em relação aqui ao que a gente vai rodar aqui para parecer que tá realmente localhost então vou abrir aqui o de bíblia caso você não tem o de bíblia vou colocar o link aí para você fazer o download ele roda em diversas plataformas roda para Windows Linux Mac é gratuito você pode utilizar sem problema nenhum tá então eu vou colocar ele aqui o link aí embaixo para você fazer o download vamos criar aqui a conexão se você utiliza outro cliente de postgri não tem problema também pode usar tá então aqui no caso eu vou colocar aqui localhost banco de dados vai ser kubenews a porta 5432 tá certoha vai ser pg hashtag 123, vou testar aqui a conexão, olha lá, bom aparentemente funcionou eu vou expandir aqui, banco de dados cubenews, beleza, tá lá criou aqui, só não tem ainda a tabela, porque eu ainda não executei a aplicação pra criar nada, mas tá aqui funcionando se eu parar aqui com ctrl c esse cara vai desatualizar e vai ou melhor vai desconectar eu não vou conseguir conectar mais mas tudo bem o objetivo

**[09:12]** aqui era realmente testar ver se estava funcionando e eu não vou precisar acessar externamente porque só a aplicação que vai acessar mas a gente já viu que tá tudo certo tá aqui rodando certinho cara então beleza agora vamos pular para rodar para criar aqui o manifesto da aplicação e botar tudo para funcionar

---

← [Criação do Cluster Kubernetes](../m07-deploy-do-kube-news/dp06-m07-a03-criacao-do-cluster-kubernetes.md) · [Deploy do Kube-News](../m07-deploy-do-kube-news/dp06-m07-a05-deploy-do-kube-news.md) →
