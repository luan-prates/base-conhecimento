---
tipo: aula
curso: "Analista de Dados"
disciplina: "Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)"
modulo: "Ambientação e conceitos fundamentais"
aula: 5
titulo: "Acessando a Google Cloud Plataform (GCP)"
duracao: "05:15"
status: transcrita
conteudo_id: 1074
video_id: "8054ba60-c196-436d-bf01-1536e2623dd6"
temas: []
---

# Acessando a Google Cloud Plataform (GCP)

[Analista de Dados](../../00-analista-de-dados.md) › [Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)](../da31-deploy-na-google-cloud-platform-gcp-usando.md) › [Ambientação e conceitos fundamentais](da31-m01-ambientacao-e-conceitos-fundamentais.md)

← [Instalando dependências + Docker no WSL](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a04-instalando-dependencias-docker-no-wsl.md) · [Informações sobre limites de uso gratuito](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a06-informacoes-sobre-limites-de-uso-gratuito.md) →

Material: <https://drive.google.com/file/d/1y1iGIKKeObPYjzcp0dl61a-HWUZhqb2c/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, bem-vindos a mais uma aula do projeto de deploy na Google Cloud usando o Cloud Run. E nessa aula a gente vai justamente falar da Google Cloud Platform, que é o ambiente da Google utilizado para serem feitos os deploys. Então, vindo aqui para minha tela, eu já vou acessar com vocês, escrevendo GCP no Google. Eu quero que vocês cliquem já nesse primeiro link que tem aqui. Comece a usar gratuitamente. Feito isso, o que vocês vão fazer? Primeiro, quem não tiver ainda uma conta no Gmail, uma conta no Google, vou pedir para vocês criarem a conta. Provavelmente vai ter, em vez desse A, vai ter um botão dizendo para se cadastrar, criar uma conta. Então, como eu já tenho essa conta, essa é a tela que aparece para mim inicialmente.

**[00:46]** A partir, considerando que vocês já tem uma conta cadastrada, eu vou vir aqui em console. É a partir daqui que a gente vai dar início ao acesso dentro da Google Cloud Platform. E aqui dentro dela, o que a gente vai fazer? A gente tem aqui diversas opções de como são utilizados alguns outros serviços, como criar uma máquina virtual, ou criar um banco de dados, ou essa opção aqui, executar apps containerizados, Cloud Run. Essa vai ser a opção que a gente vai estar utilizando, mas existem outras opções aqui. Porém, a gente vai ir até essa. Outra forma de vocês acessarem também é vindo aqui por esse menu hambúrguer aqui, no canto superior esquerdo, e vindo aqui, Cloud Run.

**[01:31]** Clicando aqui, ele vai abrir uma outra página para a gente. A gente vai precisar criar um projeto primeiro. Então, antes da gente mostrar como funciona o acesso aqui, a gente vai criar um projeto. E para isso, vamos colocar um projeto diferente. Vamos botar o meu projeto, Asimov Test. Fechou? Não é possível alterá-lo depois. Então, façam isso. Aqui, pode deixar sem organização e botam criar. Vamos criar, esperar ele criar ali. Aí, fechou. Criou o projeto. E aqui ele diz, exibindo sem organização. Beleza, perfeito. Então, dentro daqui, considerando que a gente já está aqui, pode até ver o Asimov Test, esse é o nosso projeto, a gente está dentro dele.

**[02:24]** Dentro do nosso projeto, a gente vai clicar aqui em criar serviço. Mas a gente não vai criar serviço ainda. Por que eu vou clicar aqui? Porque eu quero mostrar para vocês que para a gente poder criar o serviço, ele vai dar uma mensagem na tela. E essa mensagem vai ser essa mensagem aqui agora. Porque o que acontece? Dentro aqui da Google Cloud, a gente precisa cadastrar uma forma de pagamento. Ainda assim que seja gratuito, e eu vou falar melhor sobre a questão de ser gratuito e limites de uso na próxima aula. Porque ainda assim que seja gratuito, ela é gratuita até um certo ponto. E é sobre isso que a gente vai falar na próxima aula para esclarecer um pouquinho melhor e passar essas informações para vocês. Mas por ora, o que eu quero que vocês saibam é que ainda que seja gratuito, a gente vai precisar ter uma forma de pagamento cadastrada. Porque eventualmente, se o projeto escala muito ou alguma coisa, o usuário quiser dar um upgrade no serviço dele, ele já precisa ter uma forma de pagamento cadastrada.

**[03:18]** Por aí essa cobrança já vem de forma automática. Então a partir dessa mensagem aqui, a gente vai clicar em acessar faturamento. E dentro desse acessar faturamento, a gente vai ver aqui, vincular conta de faturamento. Porque ele não tem ainda nada. Como essa conta aqui é uma conta nova, então eu vou criar uma conta de faturamento. Se vocês já tiverem alguma forma de pagamento na conta de vocês, aí vocês podem só selecionar. E aqui, pessoal, vai aparecer para vocês a conta. Eu criei esse e-mail aqui só para fazer esse processo com vocês, test00zmov. Então eu vou dar um concordar e continuar. E aqui provavelmente ele vai pedir as informações de pagamento para vocês. Tipo de pessoa, vou botar pessoa física. E aqui ele vai pedir CPF, data de nascimento, vai pedir o endereço de vocês e tudo mais.

**[04:07]** E aí depois ele vai pedir aqui a forma de pagamento e detalhes do cartão. Feito isso, vocês vão concluir esse passo aqui e botar iniciar minha teste gratuito. E basicamente é isso. Esse vai ser o nosso acesso. A gente vai parar o nosso acesso aqui na Google Cloud nessa etapa. Depois que vocês confirmarem, ele vai voltar para a parte da GCP, que era o que a gente estava antes. Que era para aquela parte inicial lá no nosso console. Assim que vocês concluírem a etapa de pagamento, ele vai retornar para essa aba aqui provavelmente. Se não retornarem, confirmem se o cadastramento de forma de pagamento de vocês deu certo. E aí é nessa aba aqui que a gente vai voltar lá mais pra frente nas próximas aulas para retomar a nossa aventura aqui dentro da Google Cloud Platform.

**[05:00]** A gente vai retornar aqui depois de já ter organizado toda a nossa aplicação, containerizado ela, para só concluir o processo de deploy e subir a nossa aplicação para a internet. Num domínio do Google. Então até a próxima aula.

---

← [Instalando dependências + Docker no WSL](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a04-instalando-dependencias-docker-no-wsl.md) · [Informações sobre limites de uso gratuito](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a06-informacoes-sobre-limites-de-uso-gratuito.md) →
