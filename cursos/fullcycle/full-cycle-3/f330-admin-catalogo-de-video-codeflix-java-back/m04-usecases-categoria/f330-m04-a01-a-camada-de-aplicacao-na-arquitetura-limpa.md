---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 1
titulo: "A camada de aplicação na arquitetura limpa"
duracao: "02:28"
status: transcrita
conteudo_id: 8335
video_id: "0646819b-5e2b-479a-834f-81ca220560ab"
temas: []
---

# A camada de aplicação na arquitetura limpa

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Revisão do módulo](../m03-entidade-categorias/f330-m03-a14-revisao-do-modulo.md) · [Criando a estrutura base de Usecase](../m04-usecases-categoria/f330-m04-a02-criando-a-estrutura-base-de-usecase.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos ao módulo de camada de aplicação, ao módulo onde a gente vai criar os casos de uso da nossa entidade de categoria. E o porquê que é um módulo que chama Application? Esse nome, ele vem aqui do conceito do Arquitetura Limpa, o qual eu vou mostrar pra vocês agora. Então, se você não está habituado com essa imagem, fique habituado, porque a gente vai trabalhar muito com o conceito de Arquitetura Limpa somado aos conceitos do DDD. E aqui no conceito de Arquitetura Limpa, a gente tem a parte das entidades, que foi o que a gente acabou de passar, criamos a entidade de categoria. E agora a gente vem pra parte de fora, que é a parte dos casos de uso, que se você for ver aqui, é o que o Uncle Bob chama de Application Business Rules.

**[00:47]** Então, os casos de uso pertinentes às regras de negócio da aplicação, combinado? Então, é por isso que o nome se chama Application, e a gente vai estar trabalhando nos casos de uso da categoria. E quais casos de uso são esses? Bom, a gente tem o caso de uso principal, Create, depois o da listagem, Paginada, a gente tem o Delete, temos o Get por ID, e a atualização de um agregado, que no caso será o da categoria. E o que é importante de você saber aqui no nosso contexto do caso de uso? O papel dele, o papel principal do caso de uso, é conseguir orquestrar o comportamento das entidades. Então, ele que vai usar um Gateway pra buscar uma categoria, aplicar um comportamento como Update, como Ativar, Desativar, e depois Persistir, por exemplo.

**[01:41]** Então, é o caso de uso que faz essa dança das categorias. Então, por isso que ele é muito importante, e se você está se perguntando, um papel dele é chamar a parte de validação. Então, ele também, depois de criar ou atualizar, ele vai chamar a validação. Inclusive, podemos colocar no caso de uso validações, porque, como o nome próprio já diz, Application Business Rules, são regras de negócio da aplicação. Então, também podemos ter validações aqui. Então, acho que o conceito é esse. Fique bem isso na cabeça de vocês, tenha muito bem essa imagem clara, e reparem que a gente ainda não está falando de Framework, não estamos falando de detalhe, estamos falando de regras de negócio de aplicação e regras de negócio do nosso domínio. Combinado? Então, vamos à prática.

---

← [Revisão do módulo](../m03-entidade-categorias/f330-m03-a14-revisao-do-modulo.md) · [Criando a estrutura base de Usecase](../m04-usecases-categoria/f330-m04-a02-criando-a-estrutura-base-de-usecase.md) →
