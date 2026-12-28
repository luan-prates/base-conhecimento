---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Services"
aula: 4
titulo: "Definindo OrderService"
duracao: "06:21"
status: transcrita
conteudo_id: 7695
video_id: "a8bd9a44-f185-41ba-b290-9ca0c903d0e1"
temas: []
---

# Definindo OrderService

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Services](f319-m07-domain-services.md)

← [Implementando ProductService](../m07-domain-services/f319-m07-a03-implementando-productservice.md) · [Realizando cálculo com OrderService](../m07-domain-services/f319-m07-a05-realizando-calculo-com-orderservice.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Vamos criar agora aqui mais um exemplo de Order Service, de Order Service não, de Domain Service, vamos lá. Eu vou fazer o seguinte, a gente vai trabalhar com o seguinte desafio. Eu quero saber o total de todas as ordens que estão sendo geradas. Eventualmente eu quero uma espécie de um relatório, quero um valor ali que eu vou precisar, como que eu consigo saber um total? Como que eu consigo pegar essa informação? E é aí que acaba complicando. Novamente, deixa eu fechar todos esses arquivos aqui para não gerar nenhuma confusão. Vou imaginar que eu estou na minha ordem aqui, eu estou dentro de apenas uma ordem, eu consigo saber o total dessa ordem, mas como que eu consigo saber o total de diversas ordens? Perceba que eu não consigo colocar aqui, eu posso até colocar total all orders, mas daí eu vou ter que começar dentro de uma ordem, passar outras ordens ali dentro, então acaba gerando uma certa confusão e é por conta disso que a gente pode trabalhar com o Domain Service aqui nesse caso. Então vamos fazer o seguinte, eu vou criar agora sim um order.service.spec.ts E aqui eu vou dar um export, default, class order service, aqui para mim.

**[01:33]** Na realidade, esses aqui são os nossos testes, estou viajando. Describe aqui para a gente. Eu vou colocar nesse nosso describe, a gente vai colocar basicamente, que é um order.service.unit.tests, legal? E agora sim, a gente vai conseguir trabalhar com esse camarada aqui. Vamos lá, tudo bonitão. Então o que eu quero saber? Eu quero conseguir somar o total de todas as ordens que eu tenho, tá? Então o que eu vou fazer? Eu vou fazer o seguinte, eu vou criar aqui um it should get total of all orders, aqui pra mim, legal?

**[02:33]** E novamente eu vou colocar esse camarada aqui para nos ajudar. Show? E como que eu vou querer fazer esse cara aqui? Basicamente eu vou criar diversas ordens, vou colocar essas ordens numa lista, né? Olha aqui, ele está dando um exemplo aqui pra gente, mas eu não vou seguir. Eu vou colocar todas as ordens dentro de uma lista, vou somar e aí a gente precisa ter o resultado. Então o que eu vou fazer aqui no final das contas? Eu vou criar um item, const item, e eu vou colocar que é um order item aqui para nos ajudar, que é igual a new item aqui pra mim, new order item aqui. Nesse item eu vou colocar que ele é um item 1, onde eu vou chamar o nome dele de item 1, vou colocar aqui sem o valor aqui pra ele, vou colocar aqui que o produto dele é o produto 1, e eu vou colocar a quantidade desse cara aqui pra gente. Vou fazer a mesma coisa aqui com o nosso item 2, tá? Então const order item, eu vou chamar de item 1, item 2, new order item, esse cara aqui é o valor, então é um número aqui que a gente precisa colocar, esse cara aqui também é um número, às vezes o autopilot atrapalha a

**[04:15]** gente, galera. Essa era melhor ter digitado tudo na mão, legal? E agora que eu tenho os meus itens, eu vou criar uma nova ordem, e aqui ele já está trabalhando aqui, então eu vou colocar const order é igual a new order aqui pra gente, e nessa nova ordem aqui, eu vou colocar o seguinte, eu vou colocar order 1 realmente, cliente 1, e eu vou colocar o nosso item aqui pra gente, mas eu vou colocar apenas o item 1, tá? Nesse cara aqui, e eu vou criar uma ordem número 2, onde eu vou colocar order 2, vou colocar aqui, pode ser cliente 1 mesmo, e eu vou colocar item 2 aqui pra mim, legal? E agora o que acontece aqui pra mim? Eu vou precisar pegar a seguinte coisa, eu vou precisar pegar o total dessas ordens, então eu vou colocar aqui, const total é igual a, olha só que interessante, eu vou colocar o seguinte, order service, que não existe ainda, tá? Eu vou chamar isso aqui só de total mesmo, e eu vou colocar ordem normal e a ordem 2, né? A ordem 1 e ordem 2 aqui E agora, eu vou esperar o seguinte, tá? Eu vou esperar que o meu total seja 100 mais 2 vezes 2, 4, 100 mais 500, então esse valor aqui tem que ser 500 aqui pra gente, então

**[05:59]** esse é o nosso total de ordem que a gente precisa fazer, beleza? Então galera, novamente perceba, a gente tá conseguindo rodar isso por fora, então a gente precisa pegar esses tipos de informação aqui pra gente, maravilha? Um grande abraço, no próximo vídeo a gente vai fazer a implementação desse camarada aí, vamos nessa!

---

← [Implementando ProductService](../m07-domain-services/f319-m07-a03-implementando-productservice.md) · [Realizando cálculo com OrderService](../m07-domain-services/f319-m07-a05-realizando-calculo-com-orderservice.md) →
