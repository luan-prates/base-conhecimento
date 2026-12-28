---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 6
titulo: "Testando outras operações de Categoria"
duracao: "03:48"
status: transcrita
conteudo_id: 11480
video_id: "9d81b78b-e12b-4f90-8442-90ea10d3bafa"
temas: []
---

# Testando outras operações de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Primeiros testes de Categoria](../m04-categoria-entidade/f344-m04-a05-primeiros-testes-de-categoria.md) · [Dicas de extensões do VSCode para rodar os testes](../m04-categoria-entidade/f344-m04-a07-dicas-de-extensoes-do-vscode-para-rodar-os-testes.md) →

## Transcrição

**[00:00]** Continuando essa saga aqui no nosso Admin do catálogo. Nesta aula, nós vamos terminar os testes das outras operações que a gente tem ali dentro da categoria, porque a gente testou o construtor pela primeira vez na última aula, mas a gente tem ali aquele método estático, que é o Factory Methods de Criar, o Change Name, o Change Description, o Activate e o Deactivate. Então, voltando aqui para o nosso VS Code, eu já acrescentei esses testes aqui, porque é o que a gente já viu na aula anterior. O que eu fiz no caso aqui da criação, como vão ter várias variações do comando de criar, eu coloquei ele dentro de um Describe. Então, ele precisa criar uma categoria. A gente tem lá, passa apenas o nome dela.

**[00:46]** Essas informações estão sendo passadas direto para o construtor. Então, verifico ali o nosso ID, a gente não mexeu ainda, vai estar com um Undefined. O legal da gente colocar dessa forma é que, quando a gente mexer, vai quebrar o teste, vai fazer com que a gente volte aqui com certe, fazendo com que a gente garanta que o código está funcionando. Aí, verifica-se as outras informações e o código também vai ficar disponível para vocês no código-fonte. Então, eu não tenho Description aqui nesse caso, o Deactivate vai ser true, porque eu não estou passando, e a data precisa ser uma instância de data. E a data precisa ser uma instância de date. Ah, eu estou passando uma categoria com Descrição, então, a gente faz as mesmas verificações. Eu estou passando agora a criação de categoria com o Exactive igual a False, só para poder ter uma variação também.

**[01:33]** Name sempre é obrigatório. Depois, a gente vai fazer teste aqui para o nosso Category ID, mas aí eu tenho a operação de Change Name, eu poderia ter um Description aqui para ela também. Olha só como que fica a nossa execução. Eu vou rodar novamente o Watch. Até, na verdade, ele ordena, ele pega os Descriptions e joga para baixo. Esses que estão ali com o nomezinho teste foi para cima, mas aí eu tenho o Change Name, Change Description, ativar a categoria e desativar a categoria. E olhando para isso aqui, nós temos a expressividade. Quando você olha, ah, Change Name, você sabe ali que está fazendo a mudança no nome, não tem nenhum pensamento de uma obscuridade que está acontecendo por trás desse método.

**[02:23]** A mesma coisa para o Change Description. Aí vai lá e testa somente o que mudou, não preciso testar as outras coisas, a não ser que tenha alguma outra mudança. Ah, eu quero ativar a categoria, crio uma desativada, inclusive aqui, eu poderia até começar, sempre quando eu estiver criando, ao usar daqui para baixo, sempre o Create, ao invés do New. E aí ele vai salvar, rodou de novo, está ok, né? Aqui, então, eu ativo, depois verifico se está ok, crio uma ativada, desativo, verifico se está desativado. Daqui para cima, não estou utilizando o New, do teste do construtor, a gente quer utilizar o New só para garantir que ele está funcionando.

**[03:15]** Veja também o tempo de execução desses testes, eu estou dentro do Docker, dentro do WSL, 300 milissegundos aí. Isso é bem rápido, são testes de unidade, a gente ainda não tem outras partes do software, mas se tivesse também, a gente não estaria testando essas partes. E justamente isso aqui é muito rápido por estar utilizando o SWC da Vercel, que compila muito rapidamente. Maravilha, pessoal. Então, vamos continuando aqui a nossa saga, é isso aí e até a próxima.

---

← [Primeiros testes de Categoria](../m04-categoria-entidade/f344-m04-a05-primeiros-testes-de-categoria.md) · [Dicas de extensões do VSCode para rodar os testes](../m04-categoria-entidade/f344-m04-a07-dicas-de-extensoes-do-vscode-para-rodar-os-testes.md) →
