---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Build"
aula: 6
titulo: "Testar o processo de build e deploy da imagem"
duracao: "06:27"
status: transcrita
conteudo_id: 10465
video_id: "0b46e27b-c5f8-4588-9555-3b3b49fd5cfa"
temas: []
---

# Testar o processo de build e deploy da imagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Build](f338-m41-build.md)

← [Criar processo de build do github actions](../m41-build/f338-m41-a05-criar-processo-de-build-do-github-actions.md)

## Transcrição

**[00:00]** Então agora o que a gente vai fazer? Chegou a hora da verdade, onde a gente vai verificar se o Gatehub vai conseguir sim fazer o build da nossa aplicação conforme o nosso setup. Aqui no final, veja aqui. Ele faz o build e o push da nossa imagem. Ele vai mandar essa imagem lá para o nosso Docker Hub de acordo com a nossa credencial, com o nosso token e o nosso username. Eu chamei de password porque esse carinha daqui espera password. Mas a gente pode enviar sim o nosso token, que foi o que a gente fez. Beleza. Então vamos testar isso daqui. Lembrando que pelas configurações que a gente fez, como é algo mais didático, vamos usar algo da nossa branch deployment. Então vamos fazer um commit para ela primeiro. Ok, fiz aqui o nosso commit. E agora vamos ver essa branch para verificar se realmente vai funcionar.

**[01:04]** Lembrando que você tem que ir, ele só vai escutar o push para essa branch que é a única que a gente deixou. Fazer força a isso. Um git push. Manda lá para o nosso origin. O conteúdo dessa branch deployment. Enviou. Então já chegou aqui o nosso deployment. Vou utilizar aqui o meu Gatehub. Vou conferir aqui também. Veja que não vai ter nenhuma imagem ainda. Vou botar aqui a minha conta. Não tem nenhum repositório ainda, é isso que eu queria mostrar. Vamos aqui no nosso deployment. Ele está rodando aqui o nosso action.

**[01:50]** Rodando. O nosso processo de CI vai passar bonitinho. Passou. E agora vai usar o build. Esse build aqui pode demorar um pouquinho. Basta simplesmente guardar. Dando tudo certo, o que ele vai fazer? Ele vai mandar essa imagem lá para o nosso Docker Hub. Com uma tag específica, uma tag única. E depois você pode simplesmente ir no seu servidor, onde roda esse microserviço, seja no Kubernetes. O listing que vai escutar aqui e pega sempre a última tag. Ou seja, a última versão da imagem do Docker Hub. Ou de qualquer outro container register. No caso, a gente está utilizando o nosso Docker Hub. Eu podia utilizar um serviço da Amazon. Pode ser um próprio serviço meu. Posso subir um servidor e registrar todas as minhas imagens dele. Para ter uma economia de custos. Para ter um controle.

**[02:35]** Enfim. Então vamos aguardar. Para ver se ele é realmente demorado. Porque faz aquele build que eu mostrei. Que é um processo bem complexo. Para então fazer também o push. Que também é um processo complexo. Porque é uma imagem pesada. É um dos karmas do PHP. Olha só. Deu certo de primeira. Tanto o nosso processo de teste, quanto o processo de build. Confesso que estou feliz. Vamos atualizar aqui para ver. Se realmente mandou a imagem para cá. E está aqui. Bonitinha. Então você vê aqui. Criou o nosso repositório. Porque essa imagem não existia. E toda vez que ele mandar, ele vai mandar com a tag diferente. Então, por curiosidade. Está aqui. Ele mandou com a tag deployment 1.

**[03:21]** E o que a gente pode fazer inclusive. Se você quiser testar. Você pode vir aqui um docker pool. Rodar essa imagem aqui. E expor na porta. Exatamente como a gente fez. Eu não vou fazer porque é uma imagem. Veja que ela ficou. Uma imagem compressada. No final com 245 MB. Uma imagem relativamente leve. Porque tem uma aplicação lá embutida aqui dentro. Rodando com octane. Tudo bonitinho. E está ok. O que é interessante também. A gente pode. Só para nível de curiosidade. É possível. A gente utilizar essa imagem aqui. E passar para lá. Um arquivo .env. Então se você passa um arquivo .env. Para dentro do container com essa imagem. O que seria? Vem aqui no nosso projeto. Eu não vou nem subir só para nível de curiosidade mesmo. Você vê aqui.

**[04:07]** No nosso docker compose. Eu vou utilizar. Essa imagem daqui. Eu não vou utilizar. Não vou fazer build nem nada. Só para exemplificar. Vou utilizar essa imagem. Com essa tag tudo ok. Eu posso passar para lá. A configuração de env. Onde eu passo. O nosso arquivo .env. E o que isso aqui faz? Basicamente. Basicamente ele está mandando. Todas as variáveis de ambiente do nosso arquivo .env. Para dentro deste container. Então com isso. Vai utilizar só as imagens. Ou seja, vai utilizar somente as configurações. Fetadas no nosso arquivo .env. Então por exemplo. Aqui a gente está utilizando o reds. Então para mim utilizar o reds. E por enquanto. No nosso .env naturalmente. No meu caso. Eu já tinha até atualizado isso.

**[04:52]** Cadê o reds? Reds? Aqui ó. Aqui eu passei. Foi tão importante falar isso. Porque eu passei. Usado aqui de cache. Para file. Tudo aqui para as file. Para conseguir simplesmente. Fazer o build da nossa imagem. O arquivo tem que funcionar bonitinho. Mas eu posso atualizar esses valores. Aqui agora. Depois do nosso build. E utilizando essa imagem. Eu passo aqui o nosso .env file. Passando esse arquivo .env. Que vai ter as informações atualizadas. Do nome do container. Aqui ó. Como a gente. Está rodando isso aqui. Em um serviço. Cadê o nosso reds? Aí eu não tenho mais um container. Que está indo na mesma rede. Então eu tenho que passar aqui o. docker.host.internal. Tudo aquilo que eu já mostrei. Em outras coisas. Ou seja. host.docker.internal. Que aponta para a nossa máquina.

**[05:37]** E a nossa máquina. Expõe uma porta específica. Cadê? Aqui ó. Então com isso. Eu consigo utilizar o reds. E eu estou passando o reds. Para dentro do meu container. As informações dele. Enfim. Então com isso. Veja que agora eu consigo. Subir um container. Utilizando essa imagem. Se eu fosse subir esse container. Eu não precisaria de nada. Desses dados aqui de volumes. De networks. Posso completar tudo isso. De banco eu preciso. Aí de banco. Lá eu coloco o nosso .env. Também .host.internal. O docker. E a porta que está rodando. O. O container. Não precisaria do .nginx. O .db eu preciso. Do .reds eu preciso. E é isso. Então perceba. Assim que ficaria. A nossa configuração. Aqui ó. O container da nossa application. O .db. E aqui o .reds. Então é isso.

---

← [Criar processo de build do github actions](../m41-build/f338-m41-a05-criar-processo-de-build-do-github-actions.md)
