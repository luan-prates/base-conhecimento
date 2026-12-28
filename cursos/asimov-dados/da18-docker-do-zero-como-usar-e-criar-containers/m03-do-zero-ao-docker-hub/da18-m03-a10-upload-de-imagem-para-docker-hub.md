---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Do Zero ao Docker Hub"
aula: 10
titulo: "Upload de Imagem para Docker Hub"
duracao: "13:35"
status: parcial
conteudo_id: 66061
video_id: "1e04c56f-ca0d-493f-a090-10cf96e8c988"
temas: []
---

# Upload de Imagem para Docker Hub

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Do Zero ao Docker Hub](da18-m03-do-zero-ao-docker-hub.md)

← [Rodando Container usando Imagem de Produção](../m03-do-zero-ao-docker-hub/da18-m03-a09-rodando-container-usando-imagem-de-producao.md) · [Quiz 3 – Docker do zero – como usar e criar containers rodando Python](../m03-do-zero-ao-docker-hub/da18-m03-a11-quiz-3-docker-do-zero-como-usar-e-criar.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

> A legenda da plataforma termina em 10:02 de 13:35. O restante está pendente.

**[00:00]** Olá, muito bem-vindos a nossa aula do curso de Docker e, como prometido, vamos fazer aquela história do upload da nossa imagem para o Docker Hub, que é um registro de imagens. O primeiro passo que a gente vai fazer é criar uma conta. Então, eu estou aqui em hubdocker.com e eu vou colocar aqui signup para criar a conta. Vou colocar aqui o e-mail e um password desejado, tá certo? Então, eu preenchi o e-mail, o nome de usuário. Às vezes, o nome de usuário que eu tentei escolher, o api dev, já existia, então eu botei api dev2, senha e aí eu vou fazer signup. Você também pode fazer com uma conta sua do GitHub e uma conta do Google, direto. Então, eu vou fazer aqui signup, eu vou colocar salvar, tudo bem, vou continuar e eu entrei já no Docker Hub.

**[00:48]** Só que ele está dizendo que tem uma notificação no meu e-mail. Então, no meu e-mail de testes aqui, eu estou na notificação, eu vou colocar verificar o e-mail, aí ele coloca aqui algumas coisas interessantes, como coloca meu nome completo e coisas do tipo, né? Eu vou colocar somente api dev2, companhia, teste, location, Brasil, com a inglês, eu vou colocar com Z. Eu vou salvar, pronto. Acho que isso deve ser o suficiente. E vamos aqui para o Docker Hub. Em Docker Hub, vamos aqui em Hub, repositórios, para os repositórios, eu acho que está vazio, não tem nenhum. Vai aparecer Create Repository, que é para criar um repositório, onde eu vou colocar a imagem lá do aplicativo Loja.

**[01:34]** Aí eu vou colocar aqui o nome do repositório, que ele é público, né? Então, pode ser público ou privado. Vou botar aqui Loja, teste do app Loja, descrição e o nome do repositório é Loja mesmo. Então, Create, ok, ele está criado. Então, api dev2 Loja, só que não tem nada. Se eu olhar aqui em tags, não tem nada, certo? Então, agora vamos fazer o processo de upload, né? Fizemos a primeira parte de criação da conta, vamos fazer o processo de upload. Aí, para fazer o upload, eu tenho que ter um token, tá certo? Então, eu vou gerar um token. Então, você vai aqui na foto, que na verdade para mim é só uma letra A do meu perfil, não fiz a parte de colocar fotos, né? Vamos aqui em Account Settings e aparece aqui, ó, Personal Access Tokens.

**[02:22]** Então, eu vou criar um token, eu vou colocar aqui o nome do token, token traço Loja. Quando ele vai expirar, eu vou colocar Custom, hoje é dia 16 do set, eu vou colocar ele para expirar dia 17, que é amanhã, aqui no meu calendário, amanhã. E vai ser para leitura e escrita, porque eu vou precisar escrever no repositório. Então, vamos gerar essa chave. Apareceu aqui, eu vou copiar a chave. Então, eu vou abrir aqui o editor micro e chave. Para salvar a chave, é um arquivo de texto, não importa, conta, vai ser de texto, talvez até delete essa conta e se não deletar a conta, essa chave expira amanhã, bem antes do vídeo ir ao ar. Beleza!

**[03:10]** Então, com essa chave de acesso, eu posso acessar o meu repositório, tá aqui, vamos lá, Back to Tokens, ok, tá aqui o token, certo? Eu posso deletar se eu quiser ou editar o token ou desativá-lo e olhando novamente nos repositórios, aí eu vou querer fazer o upload nesse meu repositório, né? Então, vamos começar, né? Vamos começar fazendo o processo de upload. Então, no terminal, eu vou fazer docker, login, aí ele tá pedindo o quê? Meu código de confirmação é esse aqui, eu vou copiar e ele pede que eu faça a certificação pelo navegador. Então, eu vou botar aqui o botão direito, abrir link, colar, continuar, confirmar, ok? Vamos olhar no terminal, foi feito o login com sucesso, vou limpar a tela.

**[03:57]** Vamos observar que imagens eu tenho aqui, se eu já tenho a imagem construída, eu tenho a imagem da aula passada, loja 1.0, então eu tenho a imagem que eu quero fazer o upload, vou fazer um docker tag de loja 1.0, aí o nome de login que tá no site, né? Que é api dev 2 barra loja, então é api dev 2 barra, e eu vou colocar o nome do aplicativo e a tag que corresponde à versão. Se eu olhar novamente docker images, vai aparecer, ó, api dev 2 loja, certo? Versão 1.0, e se você olhar a id da imagem é a mesma, tá? Eu só criei uma tag, é a mesma imagem.

**[04:44]** Só que essa tag é correspondente ao que a gente espera lá na loja, porque quem for fazer o download dessa nossa imagem, ele vai usar essa tag aqui com 1.0, é seguido. Então, eu vou fazer agora o docker push, pra poder fazer a escrita, né? Dentro do nosso repositório, de que? De api dev 2 barra loja 1.0, e ele já tá fazendo o upload. Eu imaginei que ia precisar do token, né? Pra fazer o upload, mas ele não exigiu o token. Vamos verificar lá, se tá na loja, ok? Tá aqui 1.0 a imagem, certo? A partir daqui, a gente já pode fazer o download dessa imagem. Eu não tô muito satisfeito com o que foi feito até agora, tá? Porque eu queria que o login fosse feito com token, pra gente não ficar usando o password.

**[05:31]** No caso, ele usou o navegador, como eu já tava no logado, ele me deu uma chave, uma chave temporária, mas beleza. Vamos fazer o seguinte, vamos fazer o upload de novo. Então, eu vou deletar essa imagem que tá ali, vamos ver se atualizando ela some. Sumiu, né? Não tem nenhuma. E, no caso aqui, eu vou limpar a tela, e quando eu fizer docker login, eu vou colocar aqui username api dev 2. Aí, no caso, ele pede um access token, quando você bota o username. Quando coloca, ele vai fazer o login pelo navegador. É um pouco mais seguro, porque você vai oferecer um token que expira, né? Não é como ter a sua conta, em que quem pegar o login da sua conta, né? Ele pegar o e-mail, a senha, pode fazer o que quiser, né? Com seu repositório.

**[06:22]** Uma outra opção pra melhorar a segurança, além do token, é colocar dois fatores de autenticação, mas a gente não vai chegar tanto nessa aula. Então, vamos pegar aqui o editor micro e a chave, copiar, com ctrl-c, fazer o ctrl-shift-v, ver se dá certo. Tá, login, sucesso, beleza. Então, eu vou fazer o upload, somente o upload, porque eu já tenho a imagem com a tag correta, ó. Ok, já tá aqui, né? A gente já fez essa parte. Agora, eu quero fazer o upload, ver se, já que ele fez o login corretamente, docker, eu já tinha aqui o comando, docker push, né? Ok, tá fazendo, e pronto. E vamos verificar. Ok, tudo tranquilo. Eu só queria mencionar essa possibilidade de utilizar tokens, tá? Que é um pouco mais seguro, porque você pode ter um token que só vale, sei lá, 24 horas, ou só vale algumas horas. Naquele calendário, você viu que eu tenho possibilidade de dia e hora, então, eu posso fazer o token que vai valer só os próximos 5 minutos, por exemplo, na hora que você for fazer o upload. Beleza.

**[07:24]** Beleza. Então, eu vou fazer o seguinte. Nessa máquina, eu vou simular baixar essa imagem. Então, eu vou fazer o seguinte. Antes disso, eu vou fazer um system prune-a para apagar um monte de coisas. Vamos ver que containers eu tenho. Nenhum. Imagens, nenhuma. Agora, volume. Bom, eu tenho alguns. Tenho data, tenho vscode. Eu vou criar um outro volume chamado loja data. Eu vou utilizar no invés do volume data. Create, create, loja, volume. Bom, o volume já está criado. E aí, eu vou baixar a imagem lá do docker hub, docker pool api dev2 barra loja 1.0.

**[08:29]** Então, em qualquer máquina que você tivesse o docker instalado, você poderia fazer isso. E aí, a gente vai usar aquele comando que a gente usou na aula passada. Nas aulas passadas, não lembro se foi a passada exatamente. Para rodar essa imagem em forma de container, rodando. E colocar, ao invés do volume data, o volume loja volume. Eu ia colocar loja data, acabei colocando loja volume. Esperar um pouquinho, porque demora para baixar. Bom, ele terminou de baixar. Vamos olhar aqui nossas imagens. Nós temos só uma imagem. Então, vamos rodar. Loja volume, é um volume gerenciado pelo docker. E ele tem que ser colocado na pasta data, que é esperada, o aplicativo espera isso.

**[09:18]** O nome do container, do container eu vou chamar de api dev-loja1 e a imagem api dev2 barra loja 1.0. Vamos ver o que acontece. Ok, rodou. Vamos ver se ainda está rodando. Ainda está rodando. Está aqui o nome, rodando a dois segundos e colocou o entry point correto. Então, vamos ver o docker log de api dev-loja1. Log ou logs? Logs, está certo. Aí, o tail primeiro não acha, como antes, não acha o arquivo data. https://www.logsloja.log

---

← [Rodando Container usando Imagem de Produção](../m03-do-zero-ao-docker-hub/da18-m03-a09-rodando-container-usando-imagem-de-producao.md) · [Quiz 3 – Docker do zero – como usar e criar containers rodando Python](../m03-do-zero-ao-docker-hub/da18-m03-a11-quiz-3-docker-do-zero-como-usar-e-criar.md) →
