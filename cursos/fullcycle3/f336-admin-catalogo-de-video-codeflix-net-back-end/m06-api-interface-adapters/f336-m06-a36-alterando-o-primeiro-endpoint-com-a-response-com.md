---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 36
titulo: "Alterando o primeiro endpoint com a response com a propriedade data"
duracao: "06:01"
status: transcrita
conteudo_id: 8195
video_id: "5dc14f1c-4d55-46ec-be19-e7af1738c474"
temas: []
---

# Alterando o primeiro endpoint com a response com a propriedade data

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Criando primeiro teste com o novo padrão de response com data](../m06-api-interface-adapters/f336-m06-a35-criando-primeiro-teste-com-o-novo-padrao-de.md) · [Alterando os demais endpoints com a response com data](../m06-api-interface-adapters/f336-m06-a37-alterando-os-demais-endpoints-com-a-response-com.md) →

## Transcrição

**[00:00]** Opa, fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Na sala daqui a gente vai dar para o segmento a nossa adaptação, a adaptação do nosso contrato de API, dos endpoints, do contrato de response das APIs, utilizando o data. A gente já fez aqui no nosso teste o getCategory, onde a categoria vem dentro de uma propriedade data, na response, só que como a gente fez só no teste, está quebrando, já era de se esperar. Só um pequeno ajuste aqui no teste, porque depois que eu fiz, na hora que eu fui comentar, que eu verifiquei, aqui a gente precisa de um set também, ok? Então, só para ter um set. Ou eu poderia colocar um construtor aqui, para ele parar de ficar reclamando aqui da warning, ok? Então, deixa eu só criar um construtor, Generate Constructor, beleza.

**[00:48]** Só para ele parar de ficar dando esse warning, e a gente precisa acertar de alguma maneira, se ele estava só com o get aí não iria dar certo. Depois a gente vai fazer um refactoring, mas vamos lá. Então, ok, está quebrando, a gente já viu aqui, continua quebrando. A gente precisa colocar a nossa API para responder com um deira ali. E é isso que a gente vai fazer aí. Vamos só confirmar se continua quebrando e se está tudo certo aqui. Vamos lá, rodando, quebrou. Realmente, deira não veio, deira é nulo. É isso que a gente precisava mesmo. Aqui na nossa API, eu já tenho aqui, API Modules. Então, eu vou criar um novo carinha aqui, que vai ser o response. Vai ser um padrão de response. Response, ok?

**[01:33]** Um padrão de resposta aí para a gente. E a gente vai ter um carinha também, que ele vai chamar API Response. Vamos lá, API Response. API Response, ok, resposta do API, né? Esse carinha aqui vai ter um deira, vai ser um prop g, porque ele não vai ter o set, o set vai ser ativado, né? E aqui ele vai ser deira, né? Eu não sei bem o tipo deira, mas vai ser o tipo deira. E ele vai chamar deira mesmo, ok? Então, deira, a gente já sabe que é um generic, vamos por aqui. Deira. Ok? Vamos criar um constructor para esse cara também, exatamente igual a gente fez ali. Eu vou extrair um constructor e criar um constructor para esse cara. Vou só passar aqui a propriedade para cima, fica um pouco mais fácil da gente ver as propriedades.

**[02:20]** Beleza, deira, está aí. E a gente já sabe aqui, né? Eu vou também criar esse cara sem body, beleza. Ok. Quando constrói, passa um deira que recebe aqui, a gente vai criar um API Response com deira. Belezinha. E aqui no nosso get, cadê o nosso get? Opa, aqui está no teste, né? Vamos voltar lá no nosso controller, na verdade. Aqui no nosso get, no controller, a gente tem aqui o nosso create, ok? Logo após o create, o create, getBad é esse cara que a gente está testando lá, que a gente vai ter que alterar. Aqui a gente colocou que ele produz a resposta, e a resposta que ele produz é um category, modelOutput, né? Quando der problema, o problema a gente não precisa colocar deira, mera, esses carinhas aí vão ficar somente para os casos que dão certo.

**[03:08]** Os casos que derem erro, continua trazendo o problema inteiro. Beleza? Aqui então, a gente vai precisar de um API Response. Isso, API Response. É o que a gente chama na nossa classe, né? API Response. Beleza, é isso aqui que ele vai retornar. E aqui, logo na hora de dar o retorno, eu vou dar um new API Response e passar esse cara, só para ele mandar a response nesse formato diferenciado que o nosso cliente precisa, né? Por decisão, a gente vai acatar o que o cliente pede, né? E novamente, a gente poderia resolver isso com BFF, mas aqui no caso a gente não quis colocar um BFF, uma decisão arquitetural, a gente trouxe para dentro aqui do software, para dentro da camada de API. Mas a gente vê que mesmo estando aqui dentro, estando na camada de API, a gente alterou uma pequena faixa ali na saída do nosso endpoint, né?

**[04:00]** Uma pequena ponta, o restante, domain, application, e a maior parte aqui da camada de API também continua ok. Então, a gente não teve que alterar nada. Bom, perfeito então, adicionamos aí o nosso API Response aqui. Vamos testar para ver se esse carinha vai dar certo agora. Vamos ver. Ok, nosso carinha passou também. Eu vou rodar aqui, né, só para a gente ver também como o Swagger está nos mostrando esse cara, só para a gente bater o martelo aí. Ele vai estar mostrando que o retorno vai ter um DEIRA. Cadê? Só esperei ele abrir aqui. E a gente já passa.

**[04:45]** Opa, abriu. Se eu pego aqui, é do GET, né? O nosso GET por ID. Se eu vejo aqui a documentação, olha só, ele fala que ele vai retornar um DEIRA. Inclusive, se eu... Deixa eu listar todos aqui. Só para eu pegar uma ID para conseguir puxar ali. Vamos pegar essa ID aqui. Opa, essa ID aqui. Vamos ali no nosso GET. Aqui no GET. Tryout. Manda esse cara aqui e manda. Então, bom, está aí. Dentro do DEIRA que ele vai me retornar a nossa Category. E é isso mesmo que o nosso front precisa. É isso que a gente vai fazer. Beleza? Bom, na próxima aula, então, a gente... Eu vou fazer aqui, né, na verdade eu vou passar os demais testes, porque o que a gente vai fazer vai ser isso.

**[05:33]** Nos demais testes, a gente vai passar colocando o DEIRA e também, tanto no teste quanto aqui na API para responder. Então, na próxima aula eu só vou trazer, já pronto essa parte aí de colocar o DEIRA nos demais endpoints, e a gente vai fazer juntos o endpoint da listagem. Com o endpoint da listagem vai envolver também o Mera. E aí a gente vai fazer juntos. Beleza? Bom, então até a próxima aula. Abração. Muito obrigado por estar comigo nessa aula. E até a próxima, hein? Valeu.

---

← [Criando primeiro teste com o novo padrão de response com data](../m06-api-interface-adapters/f336-m06-a35-criando-primeiro-teste-com-o-novo-padrao-de.md) · [Alterando os demais endpoints com a response com data](../m06-api-interface-adapters/f336-m06-a37-alterando-os-demais-endpoints-com-a-response-com.md) →
