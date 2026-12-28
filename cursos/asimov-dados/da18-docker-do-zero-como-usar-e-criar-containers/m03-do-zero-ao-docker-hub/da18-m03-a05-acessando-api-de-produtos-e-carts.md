---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Do Zero ao Docker Hub"
aula: 5
titulo: "Acessando API de Produtos e Carts"
duracao: "10:26"
status: transcrita
conteudo_id: 66056
video_id: "ab4437ad-a655-4b57-b0a3-296fe4b6819d"
temas: []
---

# Acessando API de Produtos e Carts

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Do Zero ao Docker Hub](da18-m03-do-zero-ao-docker-hub.md)

← [Configuração Avançada de Logging](../m03-do-zero-ao-docker-hub/da18-m03-a04-configuracao-avancada-de-logging.md) · [Salvando dados da API](../m03-do-zero-ao-docker-hub/da18-m03-a06-salvando-dados-da-api.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula. Nós vamos continuar nosso projeto e nessa parte agora nós vamos começar a fazer as chamadas na API, mas antes disso, entenda que eu preciso de um pacote pelo menos do Python, um módulo, que seria o módulo requests para poder fazer download da API. Então, quando você está em um ambiente virtual, você ficaria tentado a fazer pip, install, requests e também um pacote para debugar que eu gosto muito que é o ipdb. Você estaria tentado a fazer isso, mas eu vou pedir que você não faça isso. Por quê? Porque junto com o material do curso aqui de Docker, você tem uma parte chamada loja, dentro do arquivo compactado e lá dentro tem esse arquivo aqui, requirements. Esse arquivo vai ter a versão exata do requests e do ipdb e todas as outras dependências que existem no projeto.

**[00:52]** Eu queria que você utilizasse esse arquivo para evitar problemas de compatibilidade, porque pode ser que no dia que você for fazer essa aula, você for acompanhar essa aula e você for instalar os pacotes, o requests tenha mudado muito a API deles lá, a maneira como eles fazem as chamadas de função e aí você vai notar que as coisas vão estar diferentes. Então, para as coisas ficarem bem iguais, vamos usar o requirements. Você pega lá da pasta do material, esse arquivo e coloca na pasta loja do nosso projeto junto com o arquivo docker, mesmo no diretório do arquivo docker. Aí a gente vai poder fazer pip install "-r", para indicar o arquivo de requirements e aí dá um enter e espera. Bem rapidinho, ele vai baixar da internet todas as dependências na versão correta.

**[01:40]** Ótimo, pronto, a gente tem todas as dependências do projeto agora e não precisa se preocupar nem instalar o ipdb nem o requests na versão correta, tá certo? Então, continuando, a gente precisa interagir, chamar a API lá do site da loja, o site da loja fake. Então, você tem, por exemplo, os produtos que estão aqui, aí para pegar todos os produtos tem que ser essa URL base mais o endpoint produtos e os carts. Eu acho que já estava no carts, é, para pegar todos os carts é a URL base e o endpoint carts, tá? Então, vamos fazer isso lá no VS Code. Então, vamos criar aqui no mesmo diretório do aplicativo o arquivo client.py, client que é em inglês, e aí aqui a gente vai escrever todo o código client, que é o código que é client dessa API, dessa API de loja, essa API fake.

**[02:36]** A gente vai fazer o import do requests e, ó, o VS Code já achou, né, o requests, então tá tudo ok. Vamos fazer o import do login, porque eu vou precisar logar algumas coisas, tá? E vamos ter uma URL base, tá? Essa URL base é a URL da API, né, da loja fake. O que muda na URL para pegar os produtos é botar products no final e carts, botar carts no final. Então, vamos definir uma função chamada, chamada getProducts e essa função vai usar o requests para obter os dados. Então, o resultado vai ser requests.get, que é o método get para a gente conseguir obter a partir da URL base e o endpoint, né, products. Quando juntar isso daqui vai ficar aquela URL de produtos, que é essa daqui, né, ou seja, vai ser o começo da string que é até ponto com barra, aí junta com products.

**[03:44]** Só que isso aqui pode dar algum erro do próprio requests, né, porque pode ser que a internet fique lenta, pode ser que a API esteja fora do ar, várias coisas. Então, vamos colocar isso aqui dentro de um try, accept e vamos pegar uma exceção do requests. Então, vai ser accept, é requests.exceptions.requestException, aí vamos dizer que essa exceção vai ser ligada a variável é e vamos logar um erro se ocorrer essa exceção. Então, vai ser login.error e a seguinte string, né, falhou em getProducts, que é o nome da função, aí o erro que aconteceu aqui.

**[04:34]** Na verdade, em vez de ser login lá na linha 3, teria que ser logger, logger.login.getLogger, assim a gente vai pegar o logger do aplicativo loja, que tem isso lá em app, essa mesma linha pode ser copiada ou colada, né, para ter certeza. E aqui não é login, né, porque a gente tem que usar o logger personalizado nosso, tá. Então, aí retornando um erro no logger, né, no caso vai dar na tela o erro ou então em arquivo, a gente vai retornar nada, none, porque houve erro. Aí, se chegar na linha 15, 16, significa que a gente não teve erro em termos de exceção, né, aí a gente vai verificar agora se o código foi 200. Então, se o resultado, o status code, né, o código de status foi diferente de 200, aí eu vou fazer a mesma coisa que aqui, né, eu vou logar um erro e retornar none.

**[05:34]** Então, eu vou colocar aqui a mensagem que era um pouco longa, o logger erro, a mensagem não conseguiu baixar produtos, status code igual, aí eu coloco aqui o código de status, né, e retorno none e finalmente eu posso agora retornar o resultado. No caso, eu quero que esse resultado, ele vai ter que ser salvo em um arquivo em algum momento, então eu vou retorná-lo como texto, em vez de ser retornado como JSON, tá, porque eu não quero ter que fazer nenhum outro tipo de transformação nem nada, é somente texto, o texto bruto que vem eu vou salvar esse texto. Então, eu vou executar essa função lá em app, quando a gente fizer help products, né, que tá baixando o produto, eu vou colocar aqui getProducts e eu vou colocar também uma importação, então from, o arquivo é client, né, client import, qual o nome da função, é getProducts, ok.

**[06:30]** Então, aqui eu estou usando a função, eu vou salvar esses dados aqui, vou botar result mesmo, por enquanto, eu vou colocar aqui o ipdb, import ipdb, ipdb.setTrace pra que o debugger pare bem aí nessa linha 30 e aí eu vou poder investigar qual é o resultado que está sendo retornado na função getProducts, tá, pra ver se o resultado está certo. Então, eu vou limpar aqui a tela do terminal, estou no ambiente virtual, ok, salvar, né, as coisas, ctrl s e vamos rodar o aplicativo, então app, barra app.py, ele já tá como executável, tá, eu já tinha colocado um changeMode pra ele, se você quiser, você pode botar assim, Python, se você preferir, tá, mas pode ser assim direto porque ele tá como executável, tá aqui os x, assim.

**[07:28]** Ah, sim, ele já botou um erro, porque eu tenho que botar, pelo menos, produtos, aí ele deve parar na linha 30, tá aqui, ele parou na linha 30, ele mostrou algumas mensagens de log, beleza, e na linha 30 eu tenho que colocar a variável result. Nossa, apareceu uma coisa diferente aqui, result e pullSelector, vamos olhar aqui no cliente o que tá acontecendo, try, accept, ah, já sei o que aconteceu, eu esqueci de colocar um return bem aqui nessa linha, vamos executar de novo, ctrl d, vamos sair, colocar aqui o result, apareceu o JSON, como eu esperava, tá, o formato é esse daqui mesmo, ok, então o getProducts tá funcionando.

**[08:13]** Vamos fazer agora a getCards, que é uma cópia, tá, então vamos sair logo aqui do debugger com o ctrl d, vamos definir aqui get, vou fazer melhor, vamos copiar isso daqui, que é muito parecida a função, e colocar aqui, vou mudar isso aqui pra cartes, aqui o endpoint é cartes também, falhou em getCartes, não consigo baixar cartes. E o resto eu acho que é tudo igual. Então lá em app, vamos colocar isso daqui, tirar daqui, colocar aqui embaixo, e só mudar de getProducts pra getCartes, e vamos importar, né, isso daqui no lugar correto.

**[09:06]** Ok, e na execução, ao invés de botar produtos, como eu quero testar o cartes, eu vou botar cartes, o debugger deve parar na linha 33, ok, parou na linha 33, vamos ver o resultado, aqui estão os cartes, tranquilamente, aqui as quantidades, título, price, quantity, tá tudo aqui. Ok, ctrl d pra sair, a gente já conseguiu testar essas duas coisas, agora vamos ver como salvar isso aqui em arquivo, tá, porque eu só tô pegando os dados, mas eu não tô salvando em arquivo, eu quero que a cada execução do programa, eu salve todos os produtos e todos os cartes de uma maneira que eu tenha um timestamp. Por que que a gente tá querendo simular? A gente tá querendo simular que esse programa ele executaria de tempos em tempos, usando o Chrome dentro do container, e salvaria no nosso volume todos os produtos.

**[10:00]** Inscreva-se no canal e ative o sininho para receber notificações de novos vídeos.

---

← [Configuração Avançada de Logging](../m03-do-zero-ao-docker-hub/da18-m03-a04-configuracao-avancada-de-logging.md) · [Salvando dados da API](../m03-do-zero-ao-docker-hub/da18-m03-a06-salvando-dados-da-api.md) →
