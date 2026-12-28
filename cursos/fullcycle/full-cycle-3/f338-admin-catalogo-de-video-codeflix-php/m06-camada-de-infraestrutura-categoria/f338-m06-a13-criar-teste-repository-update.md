---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 13
titulo: "Criar teste repository update"
duracao: "07:22"
status: transcrita
conteudo_id: 7739
video_id: "3d6f4298-acba-47e3-8053-1fc780ba85ff"
temas: []
---

# Criar teste repository update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Testar repository pagination sem dados](../m06-camada-de-infraestrutura-categoria/f338-m06-a12-testar-repository-pagination-sem-dados.md) · [Criar implementação repository update](../m06-camada-de-infraestrutura-categoria/f338-m06-a14-criar-implementacao-repository-update.md) →

## Transcrição

**[00:00]** Então agora o que é que a gente vai fazer? Nós vamos criar a nossa regra, primeiramente o teste, para fazer o update, para criar a nossa camada de update dentro do repositor de categoria. Então, abro aqui nossa interface, fica mais fácil a gente desligar por ela, pega o repositor interface e o próximo aqui é justamente o update. Vamos começar novamente pelo teste, lembrando que o meu teste não está rodando o teste está para green, mas se você está para red, você pode rodar o teste, é interessante. Vamos rodar aqui o nosso teste, repositor, teste feature e vamos entrar no nosso teste de update.

**[00:47]** O teste de update aqui tem um ponto importante e interessante de pensar, que é o seguinte, eu vou receber, veja aqui, que eu recebo a categoria que eu vou editar, e nessa categoria vai ter o ID exato da categoria, mas esse dado ele vai vir através de alguma forma do usuário, através de um UTO que passa lá para o nosso use case e tudo mais, mas perceba que esse cara aqui em específico, esse ID, ele pode ser um ID falso. Eu posso considerar duas coisas, eu posso considerar que meu use case está validando esse cara, ou seja, ele já utilizou aqui o nosso find by ID, que já estoura esse cara, ou eu posso ignorar aquilo e utilizar o find by ID para encontrar a categoria pelo ID, ou seja, vai retornar a categoria que vai passar para o meu update através desse cara aqui.

**[01:38]** Resumindo, ele primeiro pega esse, para depois passar para esse. Ou eu posso considerar que passou por lá, ou eu posso aqui de novo estourar aquele exception. Eu vou considerar isso, vou considerar que independente se ele tiver utilizado esse cara ou não, vou deixar esse método específico bem dependente. Então vou trabalhar nessa estratégia. Vamos clicar aqui, teste update not found, teste update, ID not found, aqui eu posso até copiar esse try que a gente tem aqui, isso daqui, porque se eu passo um ID inválido, ele tem que estar lá no exception, o que eu vou utilizar na exposição para chamar o método update, no update eu tenho que passar uma categoria inválida, ou seja, uma categoria que não existe.

**[02:31]** Para isso, eu vou criar aqui uma categoria, você pode criar dentro do try, não tem problema. Eu vou criar aqui uma categoria, que é da nossa entidade, que a gente enumerou aqui para entity, categor, passa apenas o name, já não tem informação obrigatória. Ok, então nesse cara aqui a gente tem um ID, então eu vou pegar esse ID aqui, e você está passando a categoria cujo ID não existe no banco, ou seja, não foi persistido. Então logo, nossa camada de infra, que é o nosso opositor, precisa estar nesse exception, e a exception é justamente essa, not found exception, perfeito.

**[03:18]** Então vamos rodar aqui o teste, ctrl T R se não tem que passar, realmente não passou, certo? Um projeto fechou o terminal. Vou criar um outro teste agora, vou clicar nesse daqui, mas agora com uma categoria que realmente existe, uma categoria que realmente exista no banco. Aqui eu vou chamar de teste update, vou criar uma categoria no banco, como que a gente faria? Através do nosso vector, chamar de categoria B, se eu variar, B, pego o nosso model, vector, e vou criar uma nova. Então agora a gente tem aqui o ID de uma categoria certa, neste caso aqui, vou criar uma nova categoria, eu vou passar agora o ID correto.

**[04:13]** Perfeito, então agora a gente tem uma categoria, ou seja, uma entidade de categoria, com o ID da categoria que realmente está persistido no banco, logo, não tem que estourar a exception. Eu posso dar um ctrl X nisso daqui, então a gente faz o update, o nome eu vou passar para um novo nome, por exemplo, update name, aí eu posso verificar se o nome está diferente do nome que está no banco. E aí o que é que ele tem que retornar? Observe que ele tem que retornar a entidade, então eu vou trocar se o tipo que está me retornando é justamente a entidade, é importante verificar esse resultado, vamos dizer, assert instance of, então eu vou verificar, ou seja, o assert instance of, primeiro parâmetro esperado, vamos ver o que é que é esperado, um entity categória, e aqui é o que a gente tem de response.

**[05:23]** Próximo, eu vou verificar se realmente alterou, no caso, o nome, e a gente poderia verificar se alterou o e-mail, a descrição, e coisas do tipo, você pode verificar tudo. Assert equals, ou possamo assert not equals, por exemplo, not equals, porque isso aqui tem que ser diferente deste. Então, o que é esperado? Esperado é este aqui, ou seja, como a gente usou o name, este aqui é o name, e este name tem que ser diferente deste aqui. Eu também posso fazer um assert equals, para verificar se realmente alterou o valor que está no banco, ou seja, passou para update name, assert equals, vou verificar agora se o valor esperado é update name, que é o nome que eu passei, é igual ao valor que o nosso response me deu.

**[06:36]** Aqui, eu estou verificando diretamente o nosso categor, na verdade, eu tenho que pegar o response, response name, eu tenho que verificar o que o nosso repositor retornou. Verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando, verificando,

---

← [Testar repository pagination sem dados](../m06-camada-de-infraestrutura-categoria/f338-m06-a12-testar-repository-pagination-sem-dados.md) · [Criar implementação repository update](../m06-camada-de-infraestrutura-categoria/f338-m06-a14-criar-implementacao-repository-update.md) →
