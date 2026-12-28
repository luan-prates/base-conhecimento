---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 13
titulo: "Criando Interface da StoreCatalogFacade"
duracao: "04:48"
status: transcrita
conteudo_id: 8625
video_id: "221b2608-819d-4fff-9693-f71a876f17ed"
temas: []
---

# Criando Interface da StoreCatalogFacade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Finalizando repositório](../m05-store-catalog/f323-m05-a12-finalizando-repositorio.md) · [Criando teste para Facade StoreCatalog](../m05-store-catalog/f323-m05-a14-criando-teste-para-facade-storecatalog.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora nesse vídeo a gente vai iniciar o nosso processo de façades, ou seja, faixada. Então o que eu vou fazer? Aqui dentro eu vou criar uma pasta chamada de façade e a primeira coisa que a gente tem que se ligar com a façade é a nossa interface. Então vou criar aqui, eu vou chamar esse camarada de storecatalog.façade.interface.ts Show de bola! E aqui, essa nossa interface, o que ela vai ter aqui no final das contas? Ela vai ter uma forma de buscar um produto e acessar todos os produtos, e quem acessar ela não tem a mínima ideia de como que isso é feito.

**[00:54]** Legal? Então o que eu vou fazer? Eu vou dar um export, default, interface, storecatalog.façade.interface. Show de bola! E agora como é que a gente vai fazer? A gente vai dizer que a gente tem um método find e a gente vai ter que dizer que a gente tem um método findall, legal? Nesse find a gente vai ter um id, legal? E o findall a gente não precisa nada, mas a gente precisa de uma promise que a gente vai acabar retornando aqui pra gente, legal? E esse cara aqui, ele vai ter uma promise de n aqui também. Agora que a gente definiu o que a gente precisa, vamos tipar essa parada de forma decente, né? Então como que a gente pode tipar?

**[01:44]** Primeira coisa que a gente pode fazer é criar um export interface, tá? Find, store, catalog, façade, input, dto. E aqui eu tenho um id com uma string, legal? E aqui eu vou colocar esse cara aqui. Show de bola! Agora a gente tem o output dto. Então vamos lá, export interface, find, store, façade, output, dto, legal?

**[02:31]** E esse output vai ser o id, o name, description e o sales price. Apesar, lembrando sempre galera, apesar desses caras serem iguais ao dto que a gente tá utilizando, eles podem mudar por razões diferentes. Então eu não estou oferindo aquela parada de dry, don't repeat yourself, eu tô inclusive seguindo o princípio da responsabilidade única. Os objetos eles mudam por razões diferentes, então cada um vai ter uma responsabilidade, legal? Por enquanto eles são iguais, mas depois eles podem ser diferentes, legal? E esse cara aqui, legal? Eu vou retornar esse cara aqui, legal? Tô feliz, tô contente.

**[03:27]** Agora no find all, eu tenho um output do find all, né? Então eu vou dar um export interface, find all, store, catalogue, façade, output, que vai ser um string, um name, um description, um sales price, mas tem um pouco diferente aqui, porque eu posso receber vários, né? Então eu vou colocar aqui, products, aqui pra mim, legal? E eu vou retornar vários aqui pra mim, posso retornar vários produtos por conta do meu find all, e eu vou colocar esse cara aqui, show de bola?

**[04:14]** Então agora, galera, a gente tá com a nossa façade definida, a gente tem um contrato. Qualquer pessoa que quer se comunicar com esse nosso módulo vai falar usando esse contrato, tá? Ninguém sabe o que tá por trás das nossas cortinas. Se eu tô usando clean architecture, se eu tô utilizando CQRS, ninguém tem ideia. O ponto é que eles têm acesso a essa interface e acabou, beleza? Próximo vídeo a gente vai iniciar a implementação disso aqui. Abração!

---

← [Finalizando repositório](../m05-store-catalog/f323-m05-a12-finalizando-repositorio.md) · [Criando teste para Facade StoreCatalog](../m05-store-catalog/f323-m05-a14-criando-teste-para-facade-storecatalog.md) →
