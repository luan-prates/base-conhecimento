---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 15
titulo: "Finalizando StoreCagalogFacade"
duracao: "06:29"
status: transcrita
conteudo_id: 8627
video_id: "527c99d1-2805-44c7-b24a-10f0dace90a6"
temas: []
---

# Finalizando StoreCagalogFacade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Criando teste para Facade StoreCatalog](../m05-store-catalog/f323-m05-a14-criando-teste-para-facade-storecatalog.md) · [Iniciando módulo Client-Adm](../m06-modulo-clientadm/f323-m06-a01-iniciando-modulo-client-adm.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que nós já temos, no final das contas, o nosso teste criado, vamos criar a nossa querida façade aqui, para ver se isso aqui tudo funciona. Então vamos lá, nossa façade vai ser o seguinte, storecatalog.façade.ts, legal, e esse nosso cara aqui, como é que ele vai ser? Vai ter que ser um sport, default, class, storecatalog.façade, implement, storecatalog.façade, interface.

**[00:46]** E esse cara aqui vai ter que implementar alguns métodos, que é o método find e o findAll, aqui pra gente. E uma vez que esse cara implementa esses métodos aqui, a gente precisa, de alguma forma, criar um construtor para passar os nossos use cases, os nossos repositórios e etc. Então aqui o que eu vou fazer, só para facilitar a nossa vida, eu vou dar um export interface useCase props, e aqui eu vou dar um find useCase, que é um findProduct useCase, e eu vou dar um findAll useCase, que é o nosso findAll useCase, ou eu poderia dizer que tudo isso é um useCase comum, para ele conseguir trabalhar, porque todos os useCase implementam a mesma interface.

**[01:45]** E agora, aqui, eu preciso de um construtor. Então o nosso construtor aqui, vamos lá, constructor, onde ele tem o useProps, e aqui eu vou fazer o seguinte, para ficar melhor, eu vou dar um private find useCase, e um private findAll useCase, e eu vou falar que esses caras são iguais, só estou organizando aqui essa nossa pegada. E agora que a gente tem tudo isso, meu povo, o que eu vou fazer simplesmente?

**[02:31]** Eu vou fazer o seguinte, eu vou no find, eu vou criar um const product igual a await isso, ponto, find useCase, ponto execute, e eu vou passar o meu ID, e obviamente esse cara é async, esse cara aqui, eu vou, esse meu promise, ele não está conseguindo achar galera. Find, store, catalogue, passage output dto, tem alguma coisa estranha, ah não está não, a gente tem que retornar, e eu vou dar um return product, para ficar melhor, mais limpo eu poderia simplesmente dar um return desse jeito, e o nosso findAll, como é que ele vai ser, return, await, this findAll useCase, execute, aqui ele tem um async, e está feito aqui a nossa façade galera, então estou feliz e contente, a única coisa que eu vou ter que fazer é ir na nossa factory, e importar essa nossa façade aqui agora, só para garantir que está tudo ok, e agora, isso tudo estando pronto, esse nosso teste deveria passar, então

**[04:17]** vamos lá galera, vamos dar um npm test, passou tudo, passou galera, estou feliz da vida, e agora que esse cara passou, eu vou alongar um pouquinho esse vídeo, e porque que eu estou dizendo, porque eu já quero criar um outro teste, que é shouldFindAllProducts, então o que eu vou fazer, eu vou criar aqui, shouldFindAllProducts, e vamos ver se ele vai botar esse cara para rodar aqui pra gente, vamos lá, ele criou a minha façade, criou o produto 1, criou o produto 2, deu um buscar, usando a minha façade, e agora a gente está verificando os dados do produto, para ver se está tudo batendo, vamos rodar agora aqui, e vamos ver se esse cara vai funcionar, funcionou, galera, então olha só que interessante, a gente simplesmente finalizou mais um módulo que nós gostaríamos, em relação a nossa pequena loja, a gente tem agora a administração, onde eu crio produtos, onde eu verifico o estoque, eu tenho o catálogo, onde eu consigo buscar um produto, ou vários produtos, obviamente a gente vai ter que ter o nosso check out, a gente vai ter que ter a administração de clientes, isso aí a gente vai fazer logo em seguida, mas o importante que eu quero

**[06:02]** mostrar aqui pra vocês a cada momento, é que todos esses módulos, eles estão cada vez mais desacoplados, e totalmente falando através de façades, guarde bem isso, porque quando a gente botar tudo para funcionar junto, você vai falar, caraca, realmente essa parada está desacoplada, e se eu tivesse que mudar isso em microserviços, ia ser barbada, então vamos que vamos pessoal, até o nosso próximo capítulo.

---

← [Criando teste para Facade StoreCatalog](../m05-store-catalog/f323-m05-a14-criando-teste-para-facade-storecatalog.md) · [Iniciando módulo Client-Adm](../m06-modulo-clientadm/f323-m06-a01-iniciando-modulo-client-adm.md) →
