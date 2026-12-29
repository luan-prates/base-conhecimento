---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 13
titulo: "RBAC - Prática Kube-Board"
duracao: "06:21"
status: transcrita
conteudo_id: 864
video_id: "a891fb31-16c4-4d0d-a53c-2a9de2e0debe"
temas: []
---

# RBAC - Prática Kube-Board

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [RBAC - Introdução](../m17-seguranca/dp06-m17-a12-rbac-introducao.md) · [RBAC - Prática (Acesso total)](../m17-seguranca/dp06-m17-a14-rbac-pratica-acesso-total.md) →

## Conteúdo

Link para o Repositório do projeto:

[https://github.com/KubeDev/kube-board](https://github.com/KubeDev/kube-board)

## Transcrição

**[00:00]** Bom, então vamos lá. Vamos começar aqui a trabalhar com RBAC na prática. E para a gente trabalhar aqui com RBAC, para você entender todas as permissões que você pode ter no Kubernetes utilizando o RBAC e o SESC Account, eu criei aqui um projeto irado, que eu tenho certeza que você vai curtir, que eu botei o nome de Cubboard. É um projeto de um dashboard bem simples, escrito escrito em Go que tem como objetivo listar os objetos do Kubernetes. Os principais objetos do Kubernetes. Para você ver na prática, a gente vai remover, adicionar permissões e você vai ver a aplicação quebrando, funcionando, listando os objetos e conseguindo visualizar todas as informações. Certo? Esse projeto como eu disse, disse é escrito em gol o repositório dele com o código fonte vai estar em baixo tá na plataforma e eu já tenho ele aqui deixou abrir aqui o projeto certo e aqui ele foi desenvolvido com gol se não me engano 1.22. Deixa eu dar uma olhada aqui no Go Mod.

**[01:07]** Aqui, ó, 1.22. Mas, se você não quiser rodar localmente, não quiser mexer nele, não tem problema. A imagem está lá no repositório já. Ou você pode utilizar aqui já para construir a imagem no seu repositório. Não tem problema nenhum. Já está aqui com o Dockerfile. Já está até, inclusive, com o manifesto Kubernetes aqui inicial para você utilizar e não tem problema nenhum. Inclusive, esse manifesto, deixa eu até colocar aqui, esse manifesto vai estar aí embaixo também na plataforma, vai estar o link do projeto mais o manifesto. Então, se você não quiser abrir o projeto, não tem problema nenhum nenhum mas eu recomendo que você é utilize que você acesse ele certo e eu vou rodar e aqui antes na minha máquina local mesmo deixa eu ver aqui a cubboard src executar aqui com o go run main opa main.go ele vai executar aqui com o go run main, opa, main.go, ele vai executar aqui e eu quero mostrar ele primeiro como funciona assim em local.

**[02:11]** Quando eu trabalho com ele assim em local, ele vai pegar as credenciais de acesso pelo meu kubiconfig, então eu vou acessar via a minha conta de usuário. Quando eu executo ele em um container, aí ele utiliza o service acount tem até o trecho de código que eu faço isso deixa eu achar ele aqui pra você ver só a nível de curiosidade deixa eu ver tá aqui ó eu verifico aqui se eu tô utilizando fora do senão ele vai utilizar aqui o inCluster config na que é o com o service account e é isso aí beleza ele utiliza aqui por padrão a porta deixa eu olhar aqui que agora eu não lembro a 3000 então se eu vir aqui ó e executar localhost 3000 eu vou abrir aqui o meu dashboard e aí eu consigo visualizar aqui isso aqui não deveria estar aqui não tem problema eu visualizo aqui ó o objeto clicando aqui no deployment e aí eu consigo listar os namespaces aqui ó consigo visualizar pelos namespaces o kubesystem eu consigo visualizar os deployments do kubesystem, aqui no caso do default, que é o próprio kubboard aqui do node list, que não tem nada o kubepublic e por aí vai, eu consigo ver outros objetos também, como o replica set, aqui utilizando o kubesystem, mesma coisa os pods, mesma coisa aqui, eu consigo visualizar todos os objetos e algumas informações dele aqui certo então como eu tô utilizando aqui o meu usuário local que é o cubiconfig de administrador

**[03:54]** do cluster kubernetes eu tenho acesso total mas agora a gente vai fazer o seguinte eu vou tirar esse cara eu vou matar aqui o processo tá e a gente vai rodar esse cara no cluster Kubernetes utilizando esse manifesto aqui esse meu arquivo de manifesto inicial então vamos lá eu vou executar aqui o kubectl apply-f tem que voltar aqui pro diretório de aula certo? então vou executar aqui o k, CUBCTL, apply-f deployment, eu vou fazer aqui o deploy, na verdade ele já estava em execução, aqui, ó, CUBCTL get pod, e ele aqui no caso, como eu botei aqui, eu tô rodando no K3D, né, com a mesma configuração que eu fiz antes, eu fiz aqui um port bind da porta 30.000, né, com a porta localuração que eu fiz antes. Eu fiz aqui um port bind da porta 30.000, com a porta local também da minha máquina 30.000.

**[04:50]** No caso, eu estou utilizando esse setup, vai funcionar. De novo, você pode utilizar qualquer cluster Kubernetes, K3D, Kine, não importa. Você pode utilizar qualquer cluster Kubernetes que vai funcionar. É só mudar ali, botando load balance Se você estiver utilizando ambiente de cloud, né? A gente já fez aqui algumas vezes E se eu vir aqui agora e colocar localhost aporta 30 mil Olha lá, eu tenho aqui a minha aplicação rodando E se eu vir aqui em deployment agora Olha lá, ele deu problema e deu erro porque vamos ver aqui ó o bctl get pod pego aqui ea gente vai ver o que aconteceu o bctl é log né coloca aqui o pod olha lá ele deu exceção qual foi a exceção que ele disparou aqui ó ele diz que esse meu usuário ó o service account default default ele não consegue listar os namespaces ou seja eu não consigo acessar os recursos utilizando o service account que eu tenho agora porque ele não tem permissão então agora vamos começar a trabalhar com o service account e o RBAC para dar o acesso correto e acessar a aplicação da forma que eu espero então agora vou fazer o seguinte eu vou cortar aqui para o vídeo e a gente vai ver como fazer no próximo

---

← [RBAC - Introdução](../m17-seguranca/dp06-m17-a12-rbac-introducao.md) · [RBAC - Prática (Acesso total)](../m17-seguranca/dp06-m17-a14-rbac-pratica-acesso-total.md) →
