---
tipo: aula
curso: "Analista de Dados"
disciplina: "APIs para iniciantes - HTTP, Requests e APIs com Python"
modulo: "Acessando APIs abertas"
aula: 2
titulo: "Schemas de resposta e parâmetros de URL"
duracao: "07:30"
status: transcrita
conteudo_id: 58655
video_id: "485f82a2-b66c-4cad-b750-063f2b6f1244"
temas: []
---

# Schemas de resposta e parâmetros de URL

[Analista de Dados](../../00-analista-de-dados.md) › [APIs para iniciantes - HTTP, Requests e APIs com Python](../da15-apis-para-iniciantes-http-requests-e-apis.md) › [Acessando APIs abertas](da15-m04-acessando-apis-abertas.md)

← [Acessando nossa primeira API](../m04-acessando-apis-abertas/da15-m04-a01-acessando-nossa-primeira-api.md) · [Combinando Requests de APIs diferentes](../m04-acessando-apis-abertas/da15-m04-a03-combinando-requests-de-apis-diferentes.md) →

Material: <https://drive.google.com/file/d/1742ZMi6IhDZ1o8Tiayh37IAyZK8B3N0Y/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, galera. Nessa aula aqui eu quero mencionar algumas coisas que vocês vão encontrar com frequência na documentação de APIs, que é o esquema da resposta e os parâmetros de URL que a gente vai testar logo em seguida aqui no código. Então, o primeiro desses pontos é aqui o esquema da resposta. Se vocês descerem aqui um pouquinho de onde começa aquele endpoint, vocês vão encontrar essa parte de responses, dizendo que quando a resposta for 200, quando der certo, então vai retornar esse esquema aqui. E o que é esse esquema? Ele está basicamente me dizendo a estrutura dos dados que vão ser retornados. Então, é uma lista, que começa com esses colchetes de dicionários, que é essa parte aqui interna que começa com chaves, com essas chaves aqui e valores, os valores sendo sempre string aqui no caso, e aí tem uma chave res, de resultados, que contém uma lista de dicionários com período e frequência.

**[00:53]** Então, ele está efetivamente me dizendo qual é a estrutura de dados que vão ser retornados. E se eu voltar aqui para o código e executar ele novamente, vou ampliar aqui para cima e passar até aqui para o lado para a gente ver isso de forma mais clara, aqui no caso, eu só estou fazendo aquele filtro, estou aplicando aqui assim, já selecionando, eu vou aprender assim para aprender o dicionário inteiro, o resultado todo. Então, aqui a gente consegue ver que as chaves estão batendo, localidade, tem aqui essa localidade, nome, o nome está aqui, res, o resultado está aqui. Pode não estar na mesma ordem, dicionários não tem ordem dentro de Python, mas os valores estão todos aqui. E sexo também está aqui embaixo. Isso tudo dentro de uma lista, o primeiro colchete aqui que está começando também fecha aqui no final, e isso está sendo indicado aqui por essa estrutura de lista.

**[01:44]** Então, gente, o esquema da resposta é basicamente isso. Ele vai mostrar qual é a estrutura esperada daquela resposta, dado que o status da resposta vai ser 200, ou seja, dado que deu certo o request que eu tentei fazer. E por que isso é importante? Nesse caso, a gente tem um dicionário até pequeno, o resultado é relativamente pequeno, mas vocês podem fazer requisições como botar lá, sei lá, um dicionário com 50 chaves, 100 chaves, pode ser uma lista com diversos elementos. E aí, se vocês estiverem olhando aqui assim direto no console, vai ser bem difícil visualmente ir olhando, mesmo utilizando o pprint aqui assim para facilitar um pouco, pode ser que fique difícil entender o que é uma lista, aí pega a chave, aí entra lá, pega um elemento. Então, acaba sendo mais fácil, muitas vezes, a gente olhar para esse esquema e entender exatamente o que está sendo retornado.

**[02:34]** Ah, é uma lista, aí dentro tem um dicionário, aí no dicionário tem essa chave, acaba sendo um pouquinho mais prático. E voltando aqui para cima, então a gente tem os nossos parâmetros de URL, e a gente vai então testar com algum deles. Tem até aqui um exemplo de um nome Ariel, um nome que a gente vê com frequência tanto para homens quanto para mulheres. A gente pode filtrar aqui o resultado por sexo feminino, passando então esse parâmetro, pontos de pergunta, sexo igual a F. Eu poderia fazer isso diretamente aqui na URL, então é só entrar aqui no final e botar aqui assim, pontos de pergunta, sexo igual a F, por exemplo, mas eu vou mostrar isso como a gente faz tipicamente usando o request, porque é uma forma um pouquinho mais fácil de estruturar os parâmetros e depois de fazer essa construção da URL final de forma automática.

**[03:21]** Então, para isso, eu vou passar aqui parâmetros, da mesma forma que a gente já fez naquelas aulas anteriores, não é verdade? E aqui eu vou passar então o parâmetro e o valor que eu quero passar, que seria sexo, o nome do parâmetro, F, o nome que eu quero buscar aqui seria Ariel, e agora eu posso passar então aqui parâmetros igual a parâmetros. Tô passando parâmetros para essa URL, que vai modificar o resultado retornado com base no que esse parâmetro contém. Se eu rodar assim, então vejam que tá retornando alguns valores, tem 1, 2, 4, 2, e se eu rodar então M, aí já são valores diferentes, um pouco mais, então tem mais homens do que mulheres, com o nome Ariel, e é esse tipo de coisa que a gente pode fazer com parâmetros.

**[04:08]** Consigo filtrar também por localidade, localidade, dois pontos, passar aqui o valor 33, esse valor aqui, só para vocês entenderem, é desse exemplo aqui assim, localidade igual a 33, no caso localidade 33 representa o Rio de Janeiro. Na próxima aula eu vou explicar exatamente de onde vem esse número 33, como é que a gente pode entender isso melhor, mas por enquanto eu vou usar assim só para a gente ver o resultado, então agora se eu rodar novamente, agora eu tô vendo só os Ariéis, Ariels, que nasceram no estado do Rio de Janeiro e de sexo masculino, então estão aqui os resultados deles, já foi feito então o filtro adicional, ele até retorna que assim, tanto o nome quanto o sexo, caso eu receba essa resposta e eu não lembre mais qual foi a localidade, qual foi o sexo que eu passei, ele retorna junto na resposta aqui nos dados. E novamente, assim como a gente fez em uma aula anterior, eu posso vir aqui assim na resposta e printar então, resposta.request.url, só para ver o URL final que foi gerado e confirmar que de fato, serviço dados, IBGE, aí o nome Ariel, ponto de pergunta, sexo igual a M, localidade 33, então esses parâmetros que eu defini aqui acabam inseridos na URL.

**[05:22]** E é muito mais fácil, muito menos trabalho de ficar botando manualmente aqui no string, porque senão eu tenho que ver certinho se eu botei ponto de pergunta, um sinal, outro, acaba sendo muito mais prático construir como dicionário e passar dessa forma aqui. Só para mostrar para vocês um exemplo onde o esquema da resposta acaba diferente, existe também o parâmetro aqui, groupBy, quando eu passar groupBy, ele vai agrupar por estados, ele sempre agrupa por estados, ele está dizendo que apenas um valor, o f, vai ser válido para o agrupamento, e aí vocês vão ver que os resultados vão voltar qual é a frequência por estado e aí não mais por década. Para fazer isso, então, eu vou tirar esse parâmetro aqui, groupBy, no caso o B é maiúsculo, esse é um ponto importante de notar, e eu tenho que passar aqui o valor, o f, que é o único valor que ele aceita.

**[06:11]** Vamos rodar agora, e aí vejam que os resultados já ficaram diferentes, ele retornou então uma lista de dicionários, aqui está o primeiro dicionário, então tem a localidade e a frequência também da população do estado e a proporção, então, por 100 mil habitantes, se eu não me engano. Esse, então, seria um outro estado, e aqui os valores, outro estado, outros valores, vamos ver se a gente encontra aqui o 33, está aqui, é o último dessa lista, então a localidade de 33, Rio de Janeiro, porque a gente já viu isso anteriormente, existe, então, ao longo de todos os dados coletados pelo IBGE, 1114 ariéis de sexo masculino, a população total do estado é essa, então a proporção por 100 mil habitantes é de 6,97.

**[06:58]** Então essa aula aqui é mais para dar essa ideia de que a gente tem esses parâmetros, a gente vai conseguir sempre ir lendo na documentação da API e entendendo que tipo de coisa que a gente pode fazer, se tem um endpoint como esse que vai retornar dados diferentes de acordo com as coisas que a gente for fazendo. Na próxima aula agora, eu quero explicar para vocês de onde que está vindo esses valores de localidade aqui e como a gente pode acessar e cruzar a chamada dessa API de nomes com a API de localidades para ter, então, o resultado final e saber de que estado está vindo cada um daqueles dados. Até lá!

---

← [Acessando nossa primeira API](../m04-acessando-apis-abertas/da15-m04-a01-acessando-nossa-primeira-api.md) · [Combinando Requests de APIs diferentes](../m04-acessando-apis-abertas/da15-m04-a03-combinando-requests-de-apis-diferentes.md) →
