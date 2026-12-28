---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "API Rest"
aula: 3
titulo: "Interceptar handlers de exceptions"
duracao: "05:36"
status: transcrita
conteudo_id: 11212
video_id: "3c8c2c0e-3de3-4a9d-a9ad-0ab8d538a9b6"
temas: []
---

# Interceptar handlers de exceptions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [API Rest](f339-m11-api-rest.md)

← [Api listar categoria pelo id](../m11-api-rest/f339-m11-a02-api-listar-categoria-pelo-id.md) · [O que vamos fazer neste capítulo](../m12-cli/f339-m12-a01-o-que-vamos-fazer-neste-capitulo.md) →

## Transcrição

**[00:00]** Agora, algo que a gente tem que fazer é justamente interceptar aquelas mensagens de erros e dar uma mensagem personalizada, por exemplo, o FUJI, quando tenta encontrar uma categoria que não existe, um endpoint que não existe, enfim, ele estoura um exception assim como tem que ser, ou seja, o core da nossa aplicação estoura um exception, chamada IntNotFoundException, porém a gente não tratou isso, então ele está dando um erro de 500, sendo que na verdade é um erro de 404, então como que a gente resolve isso? A gente vem nesse arquivo aqui do Larvel, nessa classe, então tem de App, nós temos esse handler aqui, tem de Exceptions, tem esse handler, e nele a gente vai acessar essa classe que ele estende, e aqui eu vou procurar por um método chamado Render, a gente vai reescrever esse método, eu vou copiar aqui o escopo dele, a gente vai reescrever esse método aqui, porque nele a gente consegue pegar qual exception foi lançada e customizar, essa é uma das formas de fazer, beleza, só para não esquecer, eu já faço um parent e chamo nosso método Render, respeitando aqui a estrutura dele, então a gente consegue pegar a parte dessa exception, saber qual foi a exception que foi gerada, ou seja, ela é uma instância do que?

**[01:17]** Eu faço um if, pego a exception, essa exception foi gerada, eu vou verificar se é uma instância, então instância of, do que? De Entity Not Found, que está lá no core da nossa aplicação, faz bastante senso no portal que está lá no core da aplicação, se for, aí aqui eu faço alguma coisa personalizada, por exemplo, eu dou um return, faço um response, e aqui eu posso passar, por exemplo, uma message, aí eu pego o nosso GetMessage, aí eu pego aqui a message, foi gerada lá, e como é Not Found, a gente pode retornar aqui, 1.4.0.4, ou, para ficar mais padrão, a gente pega o nosso response, e aqui eu retorno 1.0.0.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1 private function showError aqui eu recebo um string com a mensagem erro e um inteiro com o código

**[02:58]** statusCode e aqui no final das contas eu retorno isso daqui onde eu passo a message e o statusCode perfeito e aqui, agora se eu fazer um return showError onde eu passo a message e o statusCode mas deixou tudo a gente aproveitar isso maravilha se não esqueci nada essa daqui agora sim e passando aqui o id o id que a gente passou que justamente não foi encontrado e está aí 404 e assim que tem que ser deixa eu só ver se não intercepta se não me engano tem mais uma de validação deixa eu ver aqui seedWorks exceptions e nós temos essa notFound e essa EntValidateException então tem que intercepta-la também então aqui eu vou duplicar esse código aqui vou ver agora se é uma instância de EntValidateException vou importar aqui de forma diferente vou verificar se é uma instância

**[04:40]** de EntValidateException se for eu passo a mensagem e o status aqui a gente pode pegar isso aqui http 1 unprocessable entity que é um 432 que é justamente o erro de validação beleza e se não a gente conseguiu interceptar todas nossas exceptions aqui e se eventualmente estourar alguma exception no core da nossa aplicação o kernel do framework ele intercepta isso e faz o responso como tem que ser passando o status code corretamente e passando a mensagem que foi gerada enfim, então com isso agora a gente conseguiu garantir a dinâmica e não estourar um erro 500 porque no caso não é um erro 500 e sim um erro 404 no caso de notFound, então é isso aí e bora continuar

---

← [Api listar categoria pelo id](../m11-api-rest/f339-m11-a02-api-listar-categoria-pelo-id.md) · [O que vamos fazer neste capítulo](../m12-cli/f339-m12-a01-o-que-vamos-fazer-neste-capitulo.md) →
