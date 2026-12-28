---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 7
titulo: "Criando Model de Product"
duracao: "03:34"
status: transcrita
conteudo_id: 8619
video_id: "bcf37db3-c1ee-43e8-911c-8f4b77792967"
temas: []
---

# Criando Model de Product

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Implementando FindAllProducts UseCase](../m05-store-catalog/f323-m05-a06-implementando-findallproducts-usecase.md) · [Criando testes para ProductRepository](../m05-store-catalog/f323-m05-a08-criando-testes-para-productrepository.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior nós tivemos o nosso Find All Products e Use Cases desenvolvido. Agora a gente vai cuidar do repositório, ou seja, pensar em persistência de dados. Pra isso aqui, eu vou criar uma pasta chamada de Repository e dentro dessa minha pasta Repository eu vou criar o nosso Model, então eu vou colocar aqui o Product.model.ts, lembrando que esse Model que a gente vai fazer, ele tem a ver com o SQLite, se um dia você quiser mudar de URM, basta criar outro arquivo aqui e você vai estar feliz e contente. Nós não estamos criando, vamos dizer assim, um Hard Attachment, um acoplamento muito forte no nosso mecanismo de persistência, legal?

**[00:54]** Então eu vou fazer o seguinte, Export Default Product Repository, Product Repository não, a gente está nos Models, estou viajando galera, Export Default Class Product Model, Extends Model aqui pra mim, e nesse Extends Model eu vou importar, obviamente, o SQLite pra nos ajudar. Lembrando que esse cara aqui, ele vai ser uma Table, e a Table que esse cara aqui vai ter, vai ser exatamente a mesma Table que nós estamos utilizando no outro módulo, porque a gente vai compartilhar a mesma tabela.

**[01:44]** Se precisarmos, não necessariamente geraria um pouco mais de complexidade, mas nesse caso a gente vai trabalhar com a mesma Table, legal? Então eu vou colocar timestamps falsos, e aqui pra mim estou feliz e contente, vou fazer a importação dessa Annotation, e agora vamos trabalhar. Então primeira coisa, eu vou ter um ID que é uma String, vou ter também um Name, vou ter um Description, e vou ter um Sales Price. Perceba aqui que eu não estou colocando os outros campos da outra tabela, do outro Model, por quê? Porque eu não vou utilizar, só vou colocar o que eu for utilizar.

**[02:32]** Obviamente que você vai ter que tomar cuidado quando for colocar em produção, para que você possa dar um Sync e ele gerar o SQL aqui, com todos os campos de todos os módulos, tá bom? Então não podemos esquecer disso. E agora aqui a gente vai colocar, né, arroba Primary Key, a gente vai ter que ter um arroba Column aqui, e esse Column, no final das contas, ele não vai permitir o nosso Allow Null, legal? E aqui vai ser tudo a mesma coisa, mesma coisa, e mesma coisa, show?

**[03:19]** Então com isso, também já tenho o meu modo criado. Próximo vídeo a gente vai fazer os testes e o nosso repositório funcionar, beleza? Grande abraço e até o nosso próximo vídeo.

---

← [Implementando FindAllProducts UseCase](../m05-store-catalog/f323-m05-a06-implementando-findallproducts-usecase.md) · [Criando testes para ProductRepository](../m05-store-catalog/f323-m05-a08-criando-testes-para-productrepository.md) →
