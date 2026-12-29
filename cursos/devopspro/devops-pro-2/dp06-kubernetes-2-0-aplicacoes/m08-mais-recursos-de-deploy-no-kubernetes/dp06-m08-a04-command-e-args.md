---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 4
titulo: "Command e args"
duracao: "07:25"
status: transcrita
conteudo_id: 707
video_id: "851b9ccf-bb42-4939-9b96-cb22cbccf5fe"
temas: []
---

# Command e args

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Restart Policy](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a03-restart-policy.md) · [Self Healing - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a05-self-healing-introducao.md) →

## Transcrição

**[00:00]** Agora eu quero falar com você sobre o command e o args no Kubernetes, para a gente especificar um comando de inicialização de container dentro do meu pod. Porque o que acontece? Revisando um pouquinho aqui o conteúdo do Docker. Quando eu quero executar um container, quando eu quero criar um container, de container por padrão o docker ele vai utilizar a especificação de inicialização da imagem de container o entry point o cmd que é declarado dentro lá da minha imagem mas eu posso sobre escrever isso fazendo que sobre a escrevendo entre point e o cmd. Então se eu quiser por exemplo utilizar uma imagem Ubuntu para imprimir um hello world da vida, eu posso fazer aqui docker container run, isso aqui é docker, primeiro a gente está revisando um pouquinho o docker. Então docker container run, eu passo aqui o entry point para sobre escrever o entry point padrão da imagem e aí aqui eu vou passar um comando echo, vou utilizar aqui o echo para imprimir o hello world na tela, passo aqui a imagem, no caso aqui o Ubuntu e agora eu vou sobrescrever o cmd, vou passar o cmd aqui para passar o argumento para o comando echo que eu especifiquei no entry point aí eu coloco aqui na hello world dessa forma aqui ok se eu executar ele imprime hello world aqui na tela pra mim apareceu aqui alguma coisa deixa eu ver o que houve executo tá lá hello world tá aqui na criação do

**[01:46]** meu cluster kubernetes no background mas aqui ele coloca o hello world na tela certo para fazer isso no kubernetes eu posso utilizar o command e o arg eu não tenho entry point e o cmd no kubernetes mas eu posso fazer a mesma coisa utilizando o comand arg vamos abrir aqui o vs code para ver como é que a gente consegue fazer isso eu tenho aqui o arquivo que eu tava utilizando antes no caso aqui eu não vou utilizar o service vou tirar ele aqui mas eu vou utilizar aqui o pod que vai ficar mais fácil de mostrar lembrando que você não vai criar um pod sozinho, em um ambiente de produção, você vai utilizar o deployment e outros recursos que você ainda vai ver aqui no curso, mas eu vou colocar aqui um pod chamado exec, vou colocar aqui a label exec também, e aqui eu vou mudar também para exec e eu vou mudar aqui a imagem para utilizar o busy box é uma imagem muito utilizada para testes que tem lá disponível no docker aqui no caso eu vou matar isso aqui eu vou tirar e agora eu vou fazer a mesma coisa que eu fiz lá com o Ubuntu. Eu vou executar aqui o comando.

**[03:08]** No caso, eu vou utilizar o command para especificar aqui o echo. Então, o command é a mesma coisa que o entry point no doc. Então, o command substitui o entry point entry point no doc certo então o comand ele substitui o entry point certo e eu vou utilizar aqui o ar no kubernetes para passar os argumentos que vai substituir na esse carinha aqui ele vai entrar no lugar do cmd ok então eu coloco aqui agora na botar aqui ó hello hello world certo eu vou fazer aqui o seguinte eu vou depois passar aqui então vamos deixar dessa forma e agora que eu vou fazer eu vou executar aqui kubectl get apply-f deployment executo, olha lá, ele criou o meu pod se eu executar o kubectl get pod faz certo que dá certo, né?

**[04:17]** ele já até me mostra aqui que putz, foi executado com sucesso como eu utilizei aqui o meu pod foi executado com sucesso como eu utilizei aqui é o meu pode na ele executou aqui e beleza deu certo inclusive ele tá entrando aqui ó em restar-se direto porque na eu coloquei o restart como always né então posso botar aqui ó o restart policy como never vamos já colocar aqui os conceitos que a gente já aprendeu dá um clear aqui kubectl delete-f deploy a lá ele vai deletar agora dá um apply de novo. Opa. Ah, putz, eu botei aqui no nível do container.

**[05:07]** É aqui, restart policy. Beleza. Vai certo, dá certo. Kubectl, get pod. Tá lá, ele entrou em completed e agora ele não vai mostrar mais nada. Eu posso, inclusive, vir aqui, Kubectl, logs, exec. Ah lá, ele mostra para mim hello world. Então, ele sobrescreveu o comando de inicialização do container e executou exatamente o que eu especifiquei. Eu posso, inclusive, fazer algo aqui diferente. Posso executar o kubectl delete de novo, para ele deletar aqui o meu pod e eu agora vou fazer o seguinte eu vou colocar aqui para ele executar aqui com o barra bin barra sh que é o terminal e eu quero que ele execute aqui um comando que crie um arquivo para mim eu vou criar aqui lá no diretório temp um arquivo teste.txt certo aqui no caso também vou dar um sleep aqui de 120 segundos para ficar aqui dois minutos ainda rodando eu poder entrar depois nesse carinha então vou ver aqui apply beleza kubectl get pod tá rodando ainda eu vou executar aqui um kubectl exec-it exec o nome aqui do meu pod e eu vou entrar lá dentro do meu container que está sendo executado no pod sh beleza agora

**[06:48]** se eu entrar aqui no diretório temp eu tenho o meu teste.txt então sempre que eu quiser alterar o comportamento do meu container sobre escrevendo o comando de inicialização eu vou utilizar aqui o comand que vai entrar no lugar do entry point na fazer uma comparação com o doc e eu vou utilizar o ar para substituir o cmd né comparando também com o doc então sempre que você quiser alterar os comportamentos de inicialização do container na você vai utilizar o comand e o ar em conjunto

---

← [Restart Policy](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a03-restart-policy.md) · [Self Healing - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a05-self-healing-introducao.md) →
