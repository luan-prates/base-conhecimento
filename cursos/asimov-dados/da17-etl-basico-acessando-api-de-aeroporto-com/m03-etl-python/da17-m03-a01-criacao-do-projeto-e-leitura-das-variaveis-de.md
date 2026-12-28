---
tipo: aula
curso: "Analista de Dados"
disciplina: "ETL básico: acessando API de aeroporto com Python e Postman (projeto)"
modulo: "ETL Python"
aula: 1
titulo: "Criação do Projeto e Leitura das Variáveis de Ambientes"
duracao: "12:09"
status: transcrita
conteudo_id: 63791
video_id: "66ee0e61-e9da-44a4-810d-4f4ee9c2205c"
temas: []
---

# Criação do Projeto e Leitura das Variáveis de Ambientes

[Analista de Dados](../../00-analista-de-dados.md) › [ETL básico: acessando API de aeroporto com Python e Postman (projeto)](../da17-etl-basico-acessando-api-de-aeroporto-com.md) › [ETL Python](da17-m03-etl-python.md)

← [Adicionando outros endpoints ao Postman](../m02-explorando-api-com-postman/da17-m02-a04-adicionando-outros-endpoints-ao-postman.md) · [Primeiro GET usando Python](../m03-etl-python/da17-m03-a02-primeiro-get-usando-python.md) →

Material: <https://drive.google.com/file/d/1vdcCv42q-pzq2yWdyehLqfu3ljxE0VYt/view?usp=sharing>

## Transcrição

**[00:00]** Olá, bem-vindos a mais uma aula do nosso projeto de ATL utilizando Python e Postman. Vamos aqui no Postman lembrar que nós temos essas chamadas aqui, metos get para o aeroporto de Schipul. Então, nosso objetivo agora é encodificar isso aqui tudo em Python. Então, a primeira coisa que a gente vai fazer, que é o assunto dessa aula, é ter um ambiente mínimo de desenvolvimento, que envolve instalação de Python, de ambiente de virtual environment e das variáveis de ambiente que são necessárias para acessar a API. Ok, então aqui no terminal da minha máquina virtual Linux, eu vou verificar qual é o release, qual é a versão do Linux que eu estou utilizando. No caso, é uma variante do Ubuntu, é Lumbuntu, na verdade, e ela é a 24041 de longo suporte, tá certo?

**[00:53]** Então, baseado nessa versão do Linux, eu vou instalar o pacote Python necessário para criar os ambientes virtuais, os virtual environments. Então, para isso, eu vou dar o comando sudo apt install python 3.12-venv No caso, o meu já estava instalado, mas demora um pouquinho a instalação, alguns segundos. E nós vamos criar um projeto Python agora. Então, para isso, eu já vou direto no VSCode, na pasta projeto da trilha de engenharia de dados, e eu já fiz algumas alterações necessárias para o nosso projeto funcionar. Então, por exemplo, nós temos o diretório principal, que é o projeto da trilha de engenharia de dados, dois diretórios encadeados, aeroporto e ETL, arquivos init e o requirements, que é necessário para nós instalarmos tudo o que a gente precisa para codificar o projeto.

**[01:54]** São muitas requisições, é porque são requisições encadeadas. E ao longo das aulas, a gente vai verificar o que são os principais pacotes que são instalados, tá ok? Então, precisa se preocupar muito com esse arquivo requirements. Então, a primeira coisa que a gente vai precisar é criar um ambiente virtual. Então, para criar esse ambiente virtual environment, vamos fazer python3-m, que é o módulo venv e o diretório venv. Ele criou aqui o venv e se você for em bin, você vai verificar que eu tenho um python3.12. Só que eu preciso ativar esse ambiente. Então, para ativar esse ambiente, eu vou fazer o seguinte comando, source venv bin activate.

**[02:48]** Aí você vai ver que aparece aqui venv escrito no terminal. Então, isso você provavelmente vai ter que fazer toda vez ou talvez o VS Code facilite sua vida e faça isso para você. Então, agora vamos garantir que as variáveis de ambiente necessárias sejam criadas. Vamos aqui no postman e olhar o environments. Em environments, eu tenho três variáveis de ambiente. Eu só vou utilizar duas dentro do arquivo de variáveis de ambiente para o Python. Porque essas duas podem mudar para cada aplicação. O resource version não vai mudar, vai ser sempre v4 porque é a versão atual da API. E todo o nosso código vai depender dessa versão da API. Então, vamos criar essas duas variáveis de ambiente. Então, dentro do primeiro diretório aeroporto ETL, vou clicar aqui para criar o arquivo .env.

**[03:42]** E aqui eu vou colocar as variáveis de ambiente, assim como está lá na documentação do aeroporto de Esquipul. Essas variáveis aqui. Só que eu vou colocar em letra maiúscula. AppId igual, já já eu colo o valor, AppKey igual. Então, AppId, o meu é esse daqui. Lembre-se de usar o seu próprio AppId e AppKey para não dar confusão na sua API. De os recursos acabarem antes do tempo porque tem outra pessoa com a mesma chave. Então, você tem que ter a sua própria. Ok, como é que eu determino que essas variáveis de ambiente vão ser acessadas pelo Python? Bom, primeiro eu vou ter que instalar tudo o que eu preciso para o acesso da API.

**[04:28]** E aí a gente vai ter um comando bem legal que vai fazer isso para a gente. Então, para isso, eu vou fazer dentro da pasta, vou mudar para a pasta CD, aeroporto ETL. Dentro da pasta eu vou instalar tudo o que está aqui nos requirements. Lembre-se, eu estou com o ambiente virtual environment carregado para poder fazer isso. Então, eu vou fazer pip install menos R e o requirements.txt. Ele vai demorar um pouquinho, mas vai instalar tudo o que a gente necessita dentro desse diretório aqui venve. Bom, como ele instalou tudo, agora eu posso ter o comando .env. Eu estou no mesmo diretório que tem o arquivo .env e aí eu vou fazer .env list.

**[05:21]** E como ele está achando as variáveis de ambiente corretamente, significa que quando eu usar o .env para executar o Python, o Python também vai achar essas variáveis de ambiente. Se a gente for aqui no postman, você vai ver que na collection você tem vários métodos get e a diferença de um método get para outro é o endpoint ou o código que vem depois do endpoint. Por exemplo, o id. Então, a gente pode fazer uma função meio que genérica que pegue o endpoint e pegue esse código do endpoint. Então, vamos aqui no VS Code. Dentro do diretório mais interno do aeroporto .etl, eu vou criar o arquivo extrai.py.

**[06:06]** Lembrando que .etl é extract, transform e load. Então, a gente vai fazer agora o extract, que é extrair. Então, eu vou definir um método get endpoint e como todo o endpoint precisa do endpoint, ele precisa de um parâmetro adicional, que é o código, em alguns casos, que eu vou chamar de endpointid e, eventualmente, de parâmetros, que eu vou chamar de parâmetros. Então, vamos aqui na documentação e verificar em flights que ele também utiliza parâmetros adicionais. Vamos aqui em flights, no endpoint flights e está aqui esses parâmetros adicionais.

**[06:51]** Por exemplo, scheduleDate, scheduleTime, flightName, airline e por aí vai. Então, eu posso ter esses parâmetros, mas eu posso também ter o endpointid ou não, dependendo da chamada do endpoint. Por exemplo, vamos aqui no postman. No getFlights, eu só tenho um flights, eu só tenho um endpoint, mas no getFlights.id eu tenho um id, eu tenho um código. Sendo assim, tem chamadas que vão ter esse id, tem chamadas que não vão ter, tem chamadas que vão ter o parâmetro que vem depois da interrogação ou não. Então, quando é um parâmetro opcional, eu vou botar none. Então, se for none, eu vou ignorar em algum momento na nossa codificação. Mas nosso objetivo agora não é pegar os dados ainda, é só verificar se o ambiente está funcionando.

**[07:40]** Então, para isso, eu vou criar o cabeçalho, que eu vou mandar a cada chamada da API e usar para isso a documentação para me ajudar. Aqui na documentação, eu tenho isso. O meu cabeçalho tem que parecer com isso daqui. Veja, eu não posso botar as chaves aqui dentro do código, porque se você colocar isso no GitHub e deixar público, qualquer um vai ter acesso às suas chaves. Então, o que você vai fazer? Você vai tirar essas chaves daqui e pegar da variável de ambiente. Então, isso aqui vai ser um dicionário. Então, o accept vai estar entre aspas, o application também, vírgula, ok. E eu repito o procedimento para os outros.

**[08:31]** Bom, mas nós não temos ainda nossa API de AppKey. Então, para isso, eu vou pegar uma chamada do sistema operacional para retornar as variáveis de ambiente usando o pacote OS. Então, import os e aqui dentro eu vou fazer os.getenv e passar o nome da variável de ambiente que eu coloquei aqui no arquivo .env ou .env entre aspas, porque é uma literal, string. Então, OS aqui também .getenv Você cola, ah não, esse aqui não é o key. Vou pegar daqui para não dar erro de digitação. Ok. Bom, eu queria executar essa função e saber o que é que tem nesse headers aqui, o que é que vai aparecer aqui.

**[09:23]** Então, para isso, eu vou fazer aquele esqueminha do name igual, igual, main. Ou seja, se eu executar esse módulo, em vez de carregá-lo com import, essa próxima linha, linha 14, vai ser executada, que é o get endpoint. Endpoint. Eu vou colocar, por enquanto, flights. Eu não estou me importando agora se eu estou chamando API propriamente dita. E os outros dois eu não vou colocar, então vai aparecer como None. Ok, então eu teria duas opções aqui, ou retornar o headers e imprimir, ou usar um debugger.

**[10:11]** Eu vou usar um debugger que foi instalado, que é o ipdb. Então para isso eu vou colocar um import ipdb e chamar o debugger ipdb.settrace. Então ele vai parar na execução na linha 11 e chamar o debugger para mim, que eu posso fazer dentro dele alguns comandos para verificar variáveis e por aí vai. Dentro do diretório aeroporto.etl eu vou chamar o python, mas eu não posso chamar assim, python aeroporto.etl e extrair diretamente. Por que? Porque o python não sabe ainda como carregar essas variáveis de ambiente, appid e appkey. Então quem vai ensinar isso para ele é o .env, que eu vou chamar o comando run e botar traço, traço para dizer que a partir daí é só o python.

**[11:00]** Não é argumentos ou parâmetros para o comando .env. Então vamos executar. E ele parou exatamente na linha 11, onde eu tinha colocado o import. Então como eu quero verificar se o headers, ou seja, meu ambiente está sendo carregado corretamente, então eu vou colocar aqui a variável headers dentro do debugger. E apareceu, que legal, apareceu um dicionário com as variáveis de ambiente, mesmo não tendo colocado elas no código fonte. É claro, quando você fizer um commit, um push no seu git para enviar os dados lá para o GitHub, você não vai enviar o .env. Normalmente ele é ignorado no arquivo .gitignore, mas isso mais para frente.

**[11:47]** Então você não pode enviar esse arquivo de ambiente para o código fonte. Então está aí, a gente chegou num ponto que a gente tem um ambiente mínimo, que a gente pode carregar as variáveis de ambiente necessárias para acessar a API. Na próxima aula nós vamos fazer a primeira chamada da API e conseguir pegar o endpoint flights. Então até a próxima aula.

---

← [Adicionando outros endpoints ao Postman](../m02-explorando-api-com-postman/da17-m02-a04-adicionando-outros-endpoints-ao-postman.md) · [Primeiro GET usando Python](../m03-etl-python/da17-m03-a02-primeiro-get-usando-python.md) →
