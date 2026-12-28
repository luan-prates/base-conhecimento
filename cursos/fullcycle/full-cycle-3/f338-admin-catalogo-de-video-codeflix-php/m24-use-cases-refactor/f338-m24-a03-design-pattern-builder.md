---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use Cases Refactor"
aula: 3
titulo: "Design pattern builder"
duracao: "02:30"
status: transcrita
conteudo_id: 8578
video_id: "1a8741ae-413f-4953-87e7-f740a4489b8b"
temas: []
---

# Design pattern builder

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use Cases Refactor](f338-m24-use-cases-refactor.md)

← [Refactor validação dos id](../m24-use-cases-refactor/f338-m24-a02-refactor-validacao-dos-id.md) · [Design pattern builder criando a interface](../m24-use-cases-refactor/f338-m24-a04-design-pattern-builder-criando-a-interface.md) →

## Transcrição

**[00:00]** então agora a gente vai criar finalmente um partner, ou seja, nós vamos utilizar um partner para justamente construir a nossa entidade de vídeo, por quê? porque a entidade de vídeo, ela é uma entidade complexa, ou seja, é uma classe complexa ela tem várias composições, no final das contas, embora a gente abstrai esse conceito de DDD, que tem ali agregado com objetos de valor, mas no final das contas o que a gente tem ali é uma composição, e a criação dessa entidade como ela é um processo passo a passo, ela é uma criação bem complexa, e para isso a gente vai utilizar o Partner Builder, ou Builder, como você quiser dizer, e basicamente com esse Partner a gente vai trabalhar então nesse processo da criação dessa entidade e definir os passos a passo para criar ela, e a gente vai poder também criar essa entidade de diferentes formas, e aqui a gente vai poder utilizar já o Builder como um outro padrão, não sei se é um padrão, mas é algo que está dentro do próprio Builder, é considerado dele, se eu utilizar um Director, não, a gente não vai utilizar ele com necessidade, eu poderia criar, por exemplo, o nosso vídeo, nossa entidade, de diferentes formas, por exemplo, ela cria para mim a entidade de vídeo com a informação básica, com apenas isso, agora criando com o vídeo, cria ela agora com o vídeo, ou seja, com as informações básicas, com o vídeo e com, por exemplo, com a imagem, então eu vejo que eu posso criar a nossa entidade de diferentes formas, no nosso Builder aqui, o que a gente vai fazer?

**[01:20]** Eu vou definir a interface, e nessa interface eu vou definir todos os passos para a criação da nossa entidade, e primeiramente a gente tem aqui o processo de criação dos dados básicos, exatamente como a gente tem aqui, no nosso Use Case, veja que o nosso Use Case, a gente tem aqui o nosso Create Entity, perceba que esse nosso Create Entity, ele segue um passo a passo, então primeiramente a gente cria a entidade com as informações básicas, no nosso Builder a gente vai ter uma definição, ou seja, a interface do Builder, vai ter uma definição para clara, cria a entidade, outro para depois, por exemplo, eu podia ter um para colocar as categorias, outro para adicionar os gêneros, coisas do tipo, mas aqui eu já vou considerar, já do processo de criação básico da entidade, aí o que a gente pode ter depois? O que é que acontece? Veja que nesse momento a gente já muda a nossa entidade, então veja, a gente vai ter um novo Step, onde a gente adiciona um vídeo na nossa entidade, então o Builder, ele vai ser justamente para a gente centralizar a criação de um objeto complexo, que é o que a gente tem que ir, nossa entidade de vídeo, ela é um objeto complexo, e a gente vai centralizar esse processo nela, não só o processo, mas o passo a passo, ou seja, o step-by-step que a gente precisa fazer para montar a nossa entidade.

**[02:26]** Então é exatamente isso que a gente vai ver a partir da próxima aula.

---

← [Refactor validação dos id](../m24-use-cases-refactor/f338-m24-a02-refactor-validacao-dos-id.md) · [Design pattern builder criando a interface](../m24-use-cases-refactor/f338-m24-a04-design-pattern-builder-criando-a-interface.md) →
