---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 10
titulo: "Implementando testes com a autenticação nos endpoints"
duracao: "12:00"
status: transcrita
conteudo_id: 12214
video_id: "0a9e9a59-b6dd-49f5-9c17-e6cd167c0184"
temas: []
---

# Implementando testes com a autenticação nos endpoints

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Criando guardião para permissão administrativa](../m27-autenticacao/f344-m27-a09-criando-guardiao-para-permissao-administrativa.md) · [Sobre observabilidade, elastic stack e integração com o Nest.js](../m28-observabilidade/f344-m28-a01-sobre-observabilidade-elastic-stack-e-integracao.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos. Aqui é o nosso CodeFlix, nosso time do catálogo. Para a gente poder fechar esse módulo aqui na parte de testes, porque agora, fazendo ali a atribuição do guardião no controller de categoria, rodando os testes end-to-end, eles não vão funcionar, os outros vão, né? Então, como que a gente pode passar, gerar esse token de uma forma eficiente? Esse é o nosso objetivo aqui da aula. Eu quero mostrar ali como que a gente faz de uma forma simplória e depois organizando com o helper. Então, bora lá, pessoal. Quando a gente está trabalhando com supertest, uma vez que eu delimito ali o meu request e coloco qual é o verbo que eu vou usar mais à rota, aí nós temos aqui o método set.

**[00:56]** Então, eu posso passar aqui cookies, qualquer tipo de header. Então, por exemplo, eu colocaria aqui a authorization mais o meu bearer token. Aí eu poderia pegar a instância do nest, get, jwtservice. Nós temos o sign-in, ou sign, né? Para poder gerar o token, mas vamos concordar que isso aqui não seria nada produtivo. Imaginem cada chamada, ficar fazendo essas linhas aí, acaba aumentando a complexidade.

**[01:42]** Então, se a gente gerar um helper para poder nos ajudar com essas autenticações, é o ideal. Foi isso que eu fiz aqui. Então, ao invés de a gente fazer toda essa burocracia, nós vamos chamar somente dessa forma. Vai ter embutido no supertest um authenticate, passa-se ali a instância do nest e ele vai pegar o jwtservice, vai gerar um token, vai colocar esse token no header. Então, eu posso replicar isso para todo mundo conforme eu fiz aqui. Então, como que isso vai ficar? Nós temos que estender a parte de teste do supertest. Eu acabei criando um helper, que ele vai ficar aqui na parte de shared.

**[02:31]** E nós vamos importar a parte de teste do supertest, que é essa parte que nós estamos utilizando aqui, por debaixo dos panos. E aí, no prototype dele, que vai ter aqueles métodos ali, a gente vai acabar acrescentando um authenticate. E aí, eu quero receber dois parâmetros, o serviço, na verdade, a aplicação do nest, e um forceadmin, que eu acho um parâmetro interessante, porque às vezes a gente quer fazer um teste, eu não quero gerar um token admin para ver se ele vai retornar o A1403, porque é importante que a gente teste ele cada vez, porque é importante que a gente teste ele cada endpoint, para ver se ele retorna o A403 se eu não for admin, que é isso aí que vai ser ali a comprovação que a gente tem aquele check e admin guard no controller.

**[03:25]** Então, logo aqui na primeira linha dessa função, nós pegamos o serviço jwtservice, ele faz o sign e com a variável padrão aqui, que é true, ela vai colocar lá o payload com realm access roles. Caso contrário, aqui vai ser um vazio, então ele vai ter lá somente o xpyat e o isherat. Ele coloca o header aqui, pronto. Então, isso aqui poderia ser chamado de diretamente no arquivo, mas é bom que a gente chame isso ali naquela parte de carregar, quando o jest se carrega no final das contas, aí tem que tomar o devido cuidado aqui, porque se eu não colocar esse comentário, esse teste aqui, como ele está se referindo a um tipo, porque ele acaba sendo um tipo, aqui é porque eu já estendi ele, mas lá dentro do próprio supertest, vindo aqui, cadê o test?

**[04:37]** O test é uma interface, mas no final das contas ele é uma classe. Então, eu não consigo fazer... uma interface não tem prototype, né? Então, eu coloco justamente para o TypeScript ignorar isso aqui, mas eu tenho que ter o import que está sendo usado no momento que ele for convertido lá para o JavaScript. É isso aqui que a gente está fazendo a nossa extensão. Aí, não adianta nada eu fazer isso aqui, e chegando no momento de usar o método, o TypeScript vai falar que ele não existe, porque ele vai pegar sempre lá da base do supertest. Então, eu preciso fazer aquele override de tipo aí com o TypeScript. Então, eu acabei fazendo o seguinte, como eu tinha um arroba types dentro do core, eu joguei ele para fora, porque senão ia ficar muito confuso de ter vários arrobas types espalhados pela aplicação.

**[05:27]** Então, eu coloquei ele aqui em cima, tem lá o do Jest que a gente fez lá no início do curso, e o do supertest, que eu posso ter outras coisas também. Então, a gente declara ali o módulo do supertest e reescreve a interface test pegando aqui do superagent. E aí, eu coloco ali o meu método que recebe o NextApplication e o ForcedAdmin, que por padrão é igual a true, tem que colocar isso aqui, porque senão na hora de chamar o método, ele vai exigir que eu passe o segundo parâmetro. Pronto. E o importante é que a gente rode aqui o mpx.sc no emit e não tenha nada. Então, agora eu consigo chegar aqui no meu end-to-end, posso chamar até auto-indicate várias vezes.

**[06:18]** Tem ali bonitinho o meu auto-complete. Então, isso aqui dá uma outra dinâmica para os nossos tests. Então, eu vou só rodar aqui o end-to-end aqui no de categoria e vou deixar para vocês poderem brincar com os outros. Ele vai passar todos os tests aqui. Pronto. Já passou todos os testes, tudo bonitinho. Vamos rodar somente os testes de integração e os unitários, só para poder confirmar que está tudo ok e alguma coisa falhou que eu tenho que ver ainda. Está vendo que alguns testes falharam? Então, eu vou voltar aqui no meu end-to-end Está vendo que alguns testes falharam?

**[07:06]** Porque eles estão dando que a gente tem que ter a dependência ali do JWT Service. Foi exatamente no teste de integração. Então, aqui nós vamos ter mais uma dependência. Está vendo lá atrás como eu falei que se a gente não colocasse as coisas nos módulos ia ficar muito difícil montar o que a gente precisava? Então, pronto. Aqui fica com o Alphimod. E ainda assim ele está chiando comigo por conta... Ah, tá. Tem outros lugares também que a gente vai acabar precisando.

**[07:56]** Então, aqui... Vou colocar Alphimod. Vamos ver outros lugares. Aqui eu já coloquei. Aqui no Videos Handler também. Alphimod. Como a gente importa a categoria no gênero, então vai acabar tendo Alphimod aqui também. De um modo geral, vamos pensar que nesses testes de integração a gente não precisaria... De importar o Alphimod, eu posso colocar um módulo fake. Seria uma outra alternativa também interessante.

**[08:41]** Apesar que eu já tenho o Alphimod aqui. É interessante. Apesar que o JWT aí não vai representar... Um grande processamento, mas tem essa estratégia também. Quando você não precisa ali, não tem influência nenhuma... Vamos rodar de novo aqui, porque eu quero que ele reduza pelo menos o número de erros envolvidos. Acho que agora vai fechar, hein? Passou rápido aí com 6 segundos. Maravilha, pessoal. O intuito é que a gente feche esse caminho com os testes devidamente passando. E aí vai fazer com que a gente tenha aqui uma transformação.

**[09:36]** Eu quero rodar aqui os testes. Vou pegar o de gênero, por exemplo, ver se eu quebrei. Mesmo que eu não coloquei a parte de autenticação aqui em gênero. Por exemplo, eu quero ver se ele vai passar. Porque o intuito é esse. Daqui a pouco a gente vai montar aí o nosso CI. Eu acredito que vai passar tudo. Só a gente não está testando a questão de autenticação. Ficou de bola. Mas um teste muito importante que a gente tem que fazer em todos os lugares... Eu vou até copiar o que eu já implementei aqui. No começo de cada chamada, porque ela está protegida, a gente tem que testar o não estar autenticado.

**[10:33]** A gente tem que testar aqui o não estar autenticado. Então, eu vou iniciar o meu helper. Quero ver se vai retornar um 401 se eu não passar nenhum token. E se vai retornar um 403, aqui eu posso colocar authenticate. E aqui eu vou colocar falso, porque eu não vou ter o admin. Deixa ele terminar e depois eu rodo o teste novamente. Então, isso aqui tem que ser replicado. Eu preciso garantir de fato que a minha autenticação e autorização estão funcionando. Então, isso vai em cada arquivo. Vamos aguardar.

**[11:26]** Então, veja como fica fácil o uso. Passa ali o authenticate e já era. Pronto. Então, vou ter aqui em cima o teste. Se ele retorna 401 quando não está autenticado e 403 quando não está autenticado como admin. Porque aqui a gente vai acabar gerando um token que não vai ter lá aquela role admin catalog. Fui de bola, pessoal. Então, fechamos aqui a autenticação. Vamos avançando aqui para a gente poder finalizar as outras tendências do curso. É isso aí e até a próxima.

---

← [Criando guardião para permissão administrativa](../m27-autenticacao/f344-m27-a09-criando-guardiao-para-permissao-administrativa.md) · [Sobre observabilidade, elastic stack e integração com o Nest.js](../m28-observabilidade/f344-m28-a01-sobre-observabilidade-elastic-stack-e-integracao.md) →
