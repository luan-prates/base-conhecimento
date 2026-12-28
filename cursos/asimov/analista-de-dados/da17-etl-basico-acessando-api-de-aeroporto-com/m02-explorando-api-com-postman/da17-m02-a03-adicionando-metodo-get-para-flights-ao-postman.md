---
tipo: aula
curso: "Analista de Dados"
disciplina: "ETL básico: acessando API de aeroporto com Python e Postman (projeto)"
modulo: "Explorando API com Postman"
aula: 3
titulo: "Adicionando Método GET para flights ao Postman"
duracao: "11:06"
status: transcrita
conteudo_id: 63789
video_id: "086f94dd-7adb-4335-9d70-0ccf21217310"
temas: []
---

# Adicionando Método GET para flights ao Postman

[Analista de Dados](../../00-analista-de-dados.md) › [ETL básico: acessando API de aeroporto com Python e Postman (projeto)](../da17-etl-basico-acessando-api-de-aeroporto-com.md) › [Explorando API com Postman](da17-m02-explorando-api-com-postman.md)

← [Principais Conceitos do Postman](../m02-explorando-api-com-postman/da17-m02-a02-principais-conceitos-do-postman.md) · [Adicionando outros endpoints ao Postman](../m02-explorando-api-com-postman/da17-m02-a04-adicionando-outros-endpoints-ao-postman.md) →

Material: <https://drive.google.com/file/d/1vdcCv42q-pzq2yWdyehLqfu3ljxE0VYt/view?usp=sharing>

## Transcrição

**[00:00]** Olá, bem-vindos novamente. E como prometido, vamos implementar nosso primeiro método GET da API do aeroporto de Esquipul. Já toquei com o navegador aberto, o Develop Center. Vamos consultar logo a documentação. E na documentação, nós temos aqui os endpoints. E o endpoint que a gente vai implementar vai ser o endpoint Flights. Esse endpoint vai retornar uma lista de voos. Aqui a lista de flights. Para isso a gente vai precisar do nosso appid, do appkey e do resourceversion. Lembra disso? Então vamos lá. No Pultman, a primeira coisa que eu vou fazer é criar um novo workspace. Então vou aqui em Workspaces, View All Workspaces. Vou botar aqui para criar um novo. Vou criar um blank workspace, que é vazio.

**[00:49]** Vou chamar ele de Esquipul, que é o nome do aeroporto. Eu vou botar aqui como pessoal, somente para mim. Não vou compartilhar com ninguém. Vou botar aqui Create. Então ele criou aqui o seu workspace chamado Esquipul e não tem nada nesse workspace por enquanto. Então, a primeira coisa que eu vou criar é uma coleção. Eu vou usar o template REST API Basics. Como a gente só está interessado em método GET, eu vou deletar os outros métodos. Então o método POST e CHOW. O POST também. E o DELETE. Todos os três. Eu só quero o método GET. No método GET, eu tenho uma Base URL, só que essa Base URL é aquela do app test do Pultman.

**[01:35]** Eu vou trocar essa variável que está aqui dentro da própria coleção. Eu não vou colocar em variável de ambiente por enquanto. Vou deletar essa variável ID, que eu não preciso dela. E vou deixar só Base URL. Essa Base URL eu vou lá no site, na parte da documentação. No começo, no overview, ele tem aqui a URL base e depois o endpoint. Então eu vou pegar aqui a URL base, CTRL C, e eu vou colocar aqui com CTRL V. Vou salvar. E aqui dentro de GET, eu acho que o Base URL já mudou. Já mudou. O aeroporto de Esquipul. Ok, beleza.

**[02:20]** Não tem nada disso daqui, porque esse método GET, a gente quer que esteja FLIGHTS. Então, barra FLIGHTS. Deixa eu ver se eu digitei corretamente o inglês. FLIGHTS, ok. Copia e colar só para ter certeza que depois erra uma coisinha, tem que voltar tudo. Ótimo. Para os cabeçalhos, a gente precisa da APP ID, APP Key e do Research Subvention. Esses caras eu vou definir na variável de ambiente. Nós não temos ambientes diferentes, porque nós não temos um ambiente de produção ou ambiente de teste diferenciados. Não temos URLs diferentes e chaves diferentes para cada um. Então, por enquanto, eu vou chamar esse ambiente somente de teste.

**[03:10]** Vou salvar e nesse ambiente eu vou... acho que não dá para salvar ainda, porque eu não coloquei nenhuma variável. Então, eu vou colocar uma variável chamada APP ID e outra variável chamada APP Key e a última Research Subvention. Acho que é assim que se escreve. E vou copiar os valores delas e colocar aqui lá do site. Então, a APP Key está aqui a minha e ele já coloca direto para mim. Deixa eu ver aqui. É a APP ID, né. Então, aqui, agora a APP Key. E o Research Subvention é V4.

**[03:59]** Ok. Aí, vou salvar. E aqui no Get Flights, nos cabeçalhos, eu vou ter que fazer do jeito que está aqui na chamada. Tá certo? Então, a primeira coisa que eu vou fazer... Tem alguns cabeçalhos escondidos. Bom, vou apertar aqui em Hidden e ele vai mostrar aqui alguns cabeçalhos que estão já pré-definidos. Eu não estou conseguindo editar aqui diretamente. Então, o Accept que aparece aqui como Application JSON, eu vou desselecionar ele para que ele não seja enviado e vou criar o meu próprio Accept e copiar isso aqui, Application JSON. Então, mostrando aqui, você vai ter que ver que eu tenho um Accept que está sendo enviado, que é o meu e o outro que já estava pré-definido, que não está sendo enviado.

**[04:49]** Vou colocar aqui também APP ID e o valor aqui vai ser daquela variável. Então, vou botar aqui APP ID. Ele está vermelho, não porque eu não salvei. Está salvo. APP ID está salvo, mas está vermelho porque eu não carreguei o ambiente. Agora, o ambiente não tem nenhum carregado. Quando eu botar Teste, aparece a sua variável corretamente. Agora, APP Key no cabeçalho. Vou colocar também a variável APP Key. Agora, as variáveis estão começando a aparecer sem eu precisar completar.

**[05:35]** E o Resource Version. Vou colar aqui logo. Resource Version. Está com os valores que eu espero. Vou salvar. E o método GET está com somente Flights. Eu não vou botar nenhum atributo, nenhum parâmetro aqui. Desculpe, nenhum parâmetro como esse Include Delays e outros. Eu não vou colocar. Então, vamos executar esse método GET. Mandando um sent. Está tudo salvo. E deu um 404. Por que deu um 404? Eu acho que ele não está achando esse endereço aqui.

**[06:24]** Por que? Vamos ver lá. Primeiro, eu estou gostando muito desse barra a barra. Talvez Flights ou alguma coisa assim esteja escrito errado. Então, vamos fazer o seguinte teste. Vamos aqui em Flights. No site. Vamos aqui no Endpoint, Flights. E usando o appid e appkey e o Resource Version. Vamos executar um tryout. Ok. Ele não tem esse barra a barra. E talvez a Base URL esteja errada. Vamos copiar a Base URL. Vamos lá no Collection, Variables. Ok. Vamos salvar. Vamos em... Bom, aqui eu acho que eu não preciso de barra se eu tenho um barra aqui. Então, eu vou tirar esse barra daqui.

**[07:10]** Para não ficar barra a barra. Salvar. Vamos em Get. E enviar novamente. Pronto. Era isso. Aquelas duas barras. Porque eu tinha uma barra bem aqui. E tinha uma barra dentro de Base URL. Agora não tem. Então, aqui em JSON ele retornou. Todos os Flights. É uma lista. Um produto e uma lista. Entre essas duas chaves aqui. Essa e outra lá em baixo. É os dados de um voo. Aí você vai ter coisas como LessUpdateAt. Com o horário que foi atualizado. ActualLandTime. Quer dizer. O horário exato que ele pousou.

**[07:56]** Em algum lugar aqui tem a direção do voo. No caso aqui é... É A. Se eu não me engano. A é Arrival. Se eu não me engano. Vamos olhar aqui na documentação. Em Overview. O Overview é em Flights. Direction. Control F. Direction. Flight Direction. Letra A é Arrival. E D é Departure. Aqui é saída. O D e A é chegada. Então todas as coisas que a gente tem aqui em Flights. A tradução delas. O que elas significam estão aqui. Então por exemplo. Gate.

**[08:43]** Se a gente for procurar por Gate aqui. Vai ter que Gate na verdade é um portão. No caso é um portão G3. E por aí vai. Flight Name. Tem um bocado de características. Só que eu quero salvar agora esses resultados. Então tem como eu salvar esse retorno da API como exemplo. Você salva aqui em Save Response. E aparece aqui Gate Data. Só que vamos renomear isso daqui. Gate Data para Gate Flights. E aqui Renomear Gate Flights. Exemplo. Esse aqui é o exemplo do que foi visto.

**[09:35]** Do que foi retornado. Aqui o Body e aqui os Headers. Olha que interessante. Aqui em Headers você lembra daquele esquema que a gente falou em aulas anteriores do Link. Que retorna a próxima página. Daqui. A próxima página Next e a última página Last. Isso tudo foi retornado como a gente esperava. Então a gente conseguiu aqui implementar O nosso primeiro método GET usando variáveis de ambiente para a nossa ppid, appkey e researchversion, tá? E a gente conseguiu aqui salvar um exemplo retornado pela API em tempo real. E na próxima aula nós vamos implementar os outros métodos GET dos outros endpoints, que estão faltando endpoints mais específicos, como o airlines, aircraft types e destinations.

**[10:31]** A gente pode implementar, por exemplo, depois na próxima aula, o flights por ID de flight, o airline por ID de airline e o destination por ID de destination. Os nomes são diferentes, ID para a identidade do voo, airline para a identidade da linha de voo e IATA para o destino. Então a gente vai implementar todos esses métodos GET na próxima aula, tá certo? Então até a próxima aula que vai ser um pouco mais longa, um pouco mais demorada, mas bem frutífera. Até lá!

---

← [Principais Conceitos do Postman](../m02-explorando-api-com-postman/da17-m02-a02-principais-conceitos-do-postman.md) · [Adicionando outros endpoints ao Postman](../m02-explorando-api-com-postman/da17-m02-a04-adicionando-outros-endpoints-ao-postman.md) →
