---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 12
titulo: "Finalizando repositório"
duracao: "03:54"
status: transcrita
conteudo_id: 8624
video_id: "df8104c3-2df4-459e-b9e5-c69ae7e72c9d"
temas: []
---

# Finalizando repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Finalizando FindProductUseCase](../m05-store-catalog/f323-m05-a11-finalizando-findproductusecase.md) · [Criando Interface da StoreCatalogFacade](../m05-store-catalog/f323-m05-a13-criando-interface-da-storecatalogfacade.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente finalizou o nosso use case, mas agora a gente vai finalizar o nosso repositório. Então, para isso, o que a gente vai fazer é sempre testes. Não dá para viver sem testes nesse mundo. Então vamos lá, vamos testar um produto então. Should find a product. Vamos ver o que o nosso camarada aqui do Copilot nos ajudou. Should find a product, criou um produto, buscou um repositório, criou um repositório, fez o find e ele espera receber com esses valores.

**[00:45]** Então, galera, como vocês podem ver, a gente tem um amigo muito especial chamado Copilot que nos ajuda, mas basicamente é isso. A gente criou os dados no banco de dados e a gente vai tentar recuperar esses dados usando o nosso método find no repositório, legal? Então vamos lá no repositório para implementar esse método find. Ele está aqui para a gente como not implemented. Então vamos lá, o que a gente vai ter que fazer nesse cara aqui? A gente vai ter que ter um const product é igual a await, então a gente precisa de ter um async aqui e eu vou dar um product model ponto find, e esse find vai ser um find one, é isso?

**[01:34]** E nesse find one where id é igual a id que a gente vai passar aqui para a gente, beleza? E agora o resultado disso, a gente vai ter que retornar uma instância de product, legal? Então vamos lá, return new product, onde o id é igual a product id, onde o name é igual a name, description é igual a description, salesPrice é igual a salesPrice aqui para a gente, legal? Então em tese isso aqui funcionou. Agora vamos ver aqui em relação ao teste, né? Então vamos ver, find product repository spec, esse cara aqui tem que estar funcionando agora aqui para a gente.

**[02:22]** Vou dar um npm test e vamos ver se ele vai conseguir realmente achar o nosso produto. Achou o nosso produto, passou. Então galera, nesse momento, é um momento especial, deixa eu até fechar todos os arquivos aqui para não gerar nenhuma confusão. Então nesse momento a gente tem o nosso domínio feito, que nesse caso, galera, ele está mais anêmico do que não sei o que. Basicamente ele só tem getters para que a gente consiga resgatar as informações. Se você perceber, esse store catalog, ele simplesmente pega dados para exibir o catálogo, então ele, em tese, o retorno dele, o caso de uso dele, as informações dele, a forma como ele retorna seria mais importante porque ele não é um cara que persiste a informação, apesar de usar a mesma tabela do cara que cria.

**[03:15]** Mas o nosso ponto importante aqui é que a gente tem o caso de uso implementado, a gente tem o repositório implementado, a gente tem o domínio implementado, a gente tem o gateway definido. Então a partir de agora o que a gente vai precisar fazer? Nós vamos precisar criar aquela nossa façade. Por quê? Porque a façade é aquele cara que vai permitir alguém acessar o nosso módulo sem ao menos ter que conhecer o nosso módulo internamente, saber que a gente usa o zcase ou qualquer coisa desse tipo. Beleza? Então no próximo vídeo a gente vai iniciar essa implementação.

---

← [Finalizando FindProductUseCase](../m05-store-catalog/f323-m05-a11-finalizando-findproductusecase.md) · [Criando Interface da StoreCatalogFacade](../m05-store-catalog/f323-m05-a13-criando-interface-da-storecatalogfacade.md) →
