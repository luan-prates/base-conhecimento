---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Services"
aula: 3
titulo: "Implementando ProductService"
duracao: "08:10"
status: transcrita
conteudo_id: 7694
video_id: "bcb04810-3b3b-40ad-9ddf-c8b99246fc40"
temas: []
---

# Implementando ProductService

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Services](f319-m07-domain-services.md)

← [Definindo nosso ProductService](../m07-domain-services/f319-m07-a02-definindo-nosso-productservice.md) · [Definindo OrderService](../m07-domain-services/f319-m07-a04-definindo-orderservice.md) →

## Transcrição

**[00:00]** Bom, pessoal, chegou a hora de a gente colocar a nossa mão na massa e ver essa parada funcionando. Legal? Então o que eu vou fazer aqui? Eu vou criar um arquivo aqui chamado de... Na realidade não é OrderService, né? É ProductService. Eu vou... Assim, é Product.Service.ts. Eu tô viajando, galera. É Product.Service.ts e esse aqui não é OrderService, é ProductService.spec.ts, não é JS. O cara tá muito louco aqui, mas vamos que vamos, pessoal. Então agora a gente tem aqui o nosso ProductService.

**[00:45]** Esse nosso ProductService vai funcionar da seguinte forma aqui, tá? Eu vou dar um export default class ProductService aqui pra gente. E aqui o que eu vou fazer? Eu vou criar um método, tá? Meu Deus do céu, cara! Ele já fez o nosso método aqui pra gente? Nossa, o Copilot, galera, ele é uma maravilha! Então vamos ver, vamos ver se esse cara aqui faz sentido. Então vamos lá. Eu tenho um método estático chamado de IncreasePrice, onde eu tenho o Product, que vai ser uma lista de produtos, e aqui não tem jeito, eu tenho que importar essa minha lista de produtos aqui, tá?

**[01:34]** Então vamos ver se ele tem minha lista de produtos. Ele fez a importação e eu tenho aqui um Amount, tá? Então eu vou mudar esse valor de Amount pra Percentage, somente pra gente saber que é uma porcentagem aqui, e a gente, nesse caso aqui, se nós quisermos, a gente pode retornar uma nova lista de produtos, ou a gente pode retornar nossa lista de produtos também, caso a gente queira, tá? Eu posso retornar esse cara aqui, ou simplesmente eu posso retornar void. E agora o que eu vou fazer? Eu vou fazer um for it. Então pra cada produto que eu tenho na minha lista, onde eu recebo um produto, eu vou aqui fazer o seguinte, eu não vou chamar o nosso ChangePrice, eu vou chamar o nosso ChangePrice, mas o valor aqui, a nossa formuleta, não tá certa, né?

**[02:34]** A gente vai fazer o seguinte, eu vou pegar o preço do meu produto, vezes a minha percentage, legal, dividido por 100, mais o valor do meu produto, ponto Price, né? Será que é isso? Vamos ver. Então eu tô pegando a porcentagem, eu pego o valor que eu tô querendo aumentar e somo com o valor original desse meu camarada. Maravilha? Então basicamente é isso que eu vou fazer aqui com o meu produto, tá? Então se você perceber, galera, esse nosso método, né, perceba, ele não precisa guardar estado.

**[03:22]** Por que ele não precisa guardar estado? Porque simplesmente ele apenas executa uma operação nos meus produtos, legal? E o que ele faz aqui, ele nem tá retornando o void, eu poderia retornar o meu array de produtos aqui, não estaria nenhum problema também, eu poderia colocar assim, ó, product aqui nesse meu cara, que eu quero retornar, e nesse caso aqui eu dou um return product, tá? Não tem problema em relação a esse, mas perceba que aqui, nesse meu service, a gente acaba não colocando nenhum estado, legal? Vamos ver esse cara agora aqui, eu preciso, obviamente, importar meu produto, né, aqui, e obviamente eu preciso importar o meu service agora aqui, que é meu product.service, nesse cara aqui, legal?

**[04:17]** Então galera, em tese, essa parada tem que passar, legal? Vamos ver então esse cara aqui funcionando, npm test, vamos ver se esse cara vai rodar pra gente, vamos ver se ele vai encontrar algum erro, e depois ele executa os nossos testes, e todos os nossos testes passaram, e tamo junto, tá? Funcionou galera. Agora, tem uma coisa, pessoal, que é importantíssimo eu falar aqui pra você, especificamente nesse exemplo, tá? Que é um teste é o seguinte, pessoal, a gente tá trabalhando aqui com regra de domínio, a gente tá mexendo com um monte de dado que não tem necessariamente, né, que tem necessariamente regras de negócio que a gente tá querendo executar nessa camada.

**[05:07]** Porém, eu não sei se você já pensou em algum momento desse tipo. Vamos imaginar que nós temos uma loja virtual, e nessa loja virtual tem um milhão de produtos, e eu quero aumentar todos esses produtos em 10%. Você concorda comigo que não faz o menor sentido de eu dar um select num banco, trazer todos os produtos em memória, passar um a um em cada um desse produto, fazendo um for each, fazendo alteração de todos esses caras, e persistir todas essas mudanças uma a uma no meu banco de dados, não faz o menor sentido, tá?

**[05:55]** E é aí nesse momento, galera, que a gente tem que conseguir colocar a cabeça no lugar e evitar aquele famoso puritanismo, aquele extremismo, porque apesar de nós estarmos mudando algo que é uma regra de negócio, mudar algo em 20%, isso acaba passando, vamos uma regra de negócio, mas dependendo da situação que você vai fazer, ela é uma situação atômica que faz alteração em larga escala e em conjunto com um banco de dados. Então se você pensar nesse aspecto, não faz o menor sentido a gente fazer dessa forma.

**[06:40]** Vale a pena o quê? Eu criar uma espécie de um service, uma espécie de uma rotina, e rodar um único update no meu banco de dados, tá? Então isso aí que você tem que colocar o grande ponto, tá? É muito importante você entender isso, tá? Fazer isso aqui acaba sendo algo muito estranho fazer dessa forma quando a gente está falando em uma massa de dados. Então o que eu quero que você entenda nesse momento aqui é o seguinte, tá? A gente tem que utilizar o nosso bom senso, tá? A gente não pode falar é dessa forma porque mexe no meu domínio e a gente vai gerar umas transações muito loucas, às vezes o que a gente precisa é rodar uma transação no meu banco de dados, com um único comando a gente vai conseguir resolver essa história.

**[07:32]** Então tome muito cuidado na hora que vocês forem tomar as decisões, cuidado com o puritanismo, cuidado com esses detalhes, qualquer extremismo nesse ponto pode gerar, desencadear algo. E aí que é nesse momento que as suas experiências, com as suas cicatrizes, você vai começar a ter um melhor julgamento de quando utilizar cada tipo de solução. Maravilha? Mas de forma geral é isso que faz um service e para nos ajudar a gente vai desenvolver um outro service também ali do lado de order pra gente trabalhar. Maravilha? Um grande abraço aí pra você, tudo de bom. Até o nosso próximo vídeo.

---

← [Definindo nosso ProductService](../m07-domain-services/f319-m07-a02-definindo-nosso-productservice.md) · [Definindo OrderService](../m07-domain-services/f319-m07-a04-definindo-orderservice.md) →
