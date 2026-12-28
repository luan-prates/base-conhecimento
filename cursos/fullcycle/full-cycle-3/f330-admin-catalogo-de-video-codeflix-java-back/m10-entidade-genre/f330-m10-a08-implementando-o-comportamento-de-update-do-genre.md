---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 8
titulo: "Implementando o comportamento de update do genre"
duracao: "03:56"
status: transcrita
conteudo_id: 8644
video_id: "c66c78c5-7420-4015-9b44-239cf4dea734"
temas: []
---

# Implementando o comportamento de update do genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Testes do comportamento de update do genre](../m10-entidade-genre/f330-m10-a07-testes-do-comportamento-de-update-do-genre.md) · [Explicação sobre relacionamento entre agregados de categoria e gênero](../m10-entidade-genre/f330-m10-a09-explicacao-sobre-relacionamento-entre-agregados.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula passada a gente criou os TDDs aqui, né, do nosso querido método de update, né, tanto do cenário feliz quanto do cenário infeliz. E na aula de hoje, é claro, a gente vai criar a implementação desses métodos, né. Então, vamos lá no nosso queridinho gênero e a gente vai criar... Deixa eu até mover esse activate e deactivate aqui mais pra cima, né, pra antes do validate, inclusive. Ou melhor, pra debaixo do validate. E aí, em cima do activate e deactivate eu vou criar o nosso querido public, pra retornar um gênero também, o update. A gente vai fazer esse comportamento aí.

**[00:48]** Então, final string aName, final boolean isActive e final list de categoria de categoria. Foi de bola. Bom, agora aqui a gente vai ter que fazer o que? A gente vai fazer dis.name é igual a aName, vamos setar o nome. A gente pode também fazer da mesma forma como fizemos para a parte de categoria, né. Então, if isActive, activate, else deactivate.

**[01:41]** O que ele tá reclamando aqui? Opa! Activate. Beleza. Vamos colocar aqui pra baixo. E a gente também vai colocar agora dis.categories é igual a newArrayListCategories. Então, a gente vai gerar uma nova instância das categorias com essas categorias que vieram. E o dis.updatedAt é igual a InstantUtils.NowReturn is. Vamos lá no nosso... Ah! E precisamos chamar aqui também igual, exatamente igual fizemos aqui.

**[02:32]** Inclusive a gente até pode jogar isso aqui para um... extrair para um método, né. SelfValidate. A gente joga para um método, vamos jogar ele lá para baixo. Para depois os métodos públicos, né, porque ele é um método privado. E aí no... aqui no update a gente pode chamar o SelfValidate também. Perfeito. Vamos agora aqui para o nosso gênero e vamos rodar todos os testes da classe, né. A gente já verifica tudo, se tiver algum quebrando aí. Não tem nenhum quebrando. Excelente, hein. Excelente. TDDs efetivos.

**[03:19]** Então, é uma prova de que o nosso testezinho passou, né. Nosso testezinho tá sendo efetivo. Esses do update aqui, né. Atualizamos suas informações e também fizemos suas variações no update. Agora a gente tá validando direto nos métodos que fazem alterações. Diferente do categoria que era uma validação tardia. Uma validação externa que também existe, tá. Que é muito falada no livro vermelho do Implementing Domain Driven Design do Van Vernon. Bom, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes do comportamento de update do genre](../m10-entidade-genre/f330-m10-a07-testes-do-comportamento-de-update-do-genre.md) · [Explicação sobre relacionamento entre agregados de categoria e gênero](../m10-entidade-genre/f330-m10-a09-explicacao-sobre-relacionamento-entre-agregados.md) →
