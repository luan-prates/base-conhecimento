---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 14
titulo: "Dica rápida hooks do junit usando o beforeeach"
duracao: "02:01"
status: transcrita
conteudo_id: 8348
video_id: "d70fe1b8-477b-4248-b9bf-05833dade407"
temas: []
---

# Dica rápida hooks do junit usando o beforeeach

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Cobrindo com demais cenários de teste o caso de uso de atualização de categoria](../m04-usecases-categoria/f330-m04-a13-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Testes unitários do caso de uso de delete de categoria](../m04-usecases-categoria/f330-m04-a15-testes-unitarios-do-caso-de-uso-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje é uma dica rápida que a gente não colocou ainda aqui, mas é interessante pôr tanto no create quanto no update, que são os hooks de execução antes dos testes, depois dos testes ou depois de todos os testes, antes de todos os testes. O que é isso? O JUnit, que é a nossa ferramenta de teste, ele disponibiliza alguns hooks que a gente configura com base em anotação ou com base em uma implementação de interface, que são hooks pra gente fazer alguma coisa. Fazer o que, por exemplo? Então vamos lá, vamos criar um primeiro hook que é o cleanup. Esse hook vai chamar o moquito.reset passando algumas classes que tiveram algum comportamento mocado.

**[00:55]** E quando que eu quero executar esse método? Eu quero executar beforeEach, ou seja, antes de cada beforeEach teste. Então, toda vez antes do teste, o meu JUnit, essa ferramenta de teste, vai executar esse método aqui, que é basicamente a gente fazer um reset nos moques que a gente tem na classe, pra garantir que nenhum comportamento está sendo passado indevidamente de um teste pro outro. Esse cara é um cara muito valioso, a gente não pode esquecer. Eu vou até rodar aqui com o modo debug pra vocês entenderem. Então está estartando aqui o nosso testezinho. Pra vocês estarem vendo, passou aqui, passou aqui de novo, passou aqui de novo. Pra cada um dos testes, ele vai ser passado aqui para que a gente faça uma limpeza justamente do contexto desses moques.

**[01:50]** E assim a gente garante que um teste que mocou alguma coisa não vai estar interferindo no outro teste. Foi de bola? Diquinha rápida aí, e a gente vai começar a usar daqui pra frente. Vejo vocês nas próximas aulas.

---

← [Cobrindo com demais cenários de teste o caso de uso de atualização de categoria](../m04-usecases-categoria/f330-m04-a13-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Testes unitários do caso de uso de delete de categoria](../m04-usecases-categoria/f330-m04-a15-testes-unitarios-do-caso-de-uso-de-delete-de.md) →
