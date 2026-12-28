---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 1
titulo: "TDD e model de gênero"
duracao: "05:10"
status: parcial
conteudo_id: 8020
video_id: "ba700604-ccd9-41a2-ab34-32d56a08b711"
temas: []
---

# TDD e model de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Spies nos testes de unidade de genre](../m11-usecase-de-generos/f338-m11-a13-spies-nos-testes-de-unidade-de-genre.md) · [Modelagem da tabela de gêneros e relacionamentos](../m12-infrastructure-genres/f338-m12-a02-modelagem-da-tabela-de-generos-e-relacionamentos.md) →

## Transcrição

> A legenda da plataforma termina em 03:33 de 05:10. O restante está pendente.

**[00:00]** Olá, seja muito bem-vindo, seja muito bem-vinda a camada de infra agora de Genuine. Então, a gente vai trabalhar justamente nessas features a partir de agora. Então, vamos seguir novamente agora todo o ciclo do TDD, que a gente pegou bem a fundo neste módulo aqui, que é o nosso módulo de Genuine, e vamos continuar nessa mesma pegada. Então, é isso aí, e bora para a tela. A primeira coisa que a gente vai fazer aqui é abrir o meu terminal em CTRL J. É importante lembrar também que todos os testes estão passando. A gente começa aqui a roder os testes com PHP Hidesign, PHP Hidesign Test. Está tudo passando bonitinho, maravilha, sempre tem que ser. Deixa eu fechar esse terminal de teste aqui. Beleza. Então, vamos criar aqui o nosso teste unitário do módulo, do módulo. Então, nós vamos criar aqui a nossa entidade que representa a tabela do nosso banco.

**[00:56]** O seguinte é que a mesma maneira que a gente fez os outros, a gente nem precisa criar o teste unidade através do Hidesign aqui, até possa, porque fica mais fácil, mas a gente já tem algo pré-implementado. Então, meio que CTRL C, CTRL V, inclusive a gente tem tudo na dinâmica, que ficou bem interessante essas partes. Nossa entidade aqui vai de App, Models. A gente colocou aqui um módulo Test Case, e isso centraliza muita coisa para a gente. Isso ajuda bastante, bastante. Lá, simplesmente, tem a class que implementa, ou seja, existente, e essa é a nossa class abstrata que precisa, então, implementar esses caras aqui, ou seja, esses métodos. E tudo que a gente pode reaproveitar de lógica está aqui. Nossa dinâmica aqui é bem útil. Então, o que a gente pode fazer? Para facilitar, eu vou no Ctrl Shift S, eu vou salvar esse cara aqui com o nome de Gen, Gen Unit Test, eu nomeio aqui o nome da class, Gen Unit Test, vamos empoisar aqui o nosso módulo Gen. Então, o método módulo que retorna Gen, está retornando erradamente porque esse módulo ainda não existe, aí a gente vai crê-lo agora, e ele vai começar a implementar essas fruits aqui, HasFactor, self-delete, perfeito, e os filhos vai ser o id, o name, e o que a gente tem mais dele? Tem o executive, tem testes, perfeito, então é isso.

**[02:22]** Então, o nosso módulo precisa ter essa estrutura aqui, o nosso teste garante essa estrutura do nosso módulo. Se não tiver, não vai passar pelos testes. Perfeito, perfeito, perfeito, perfeito. Então, eu vou no Ctrl J agora, agora sim a gente cria o nosso módulo, PHP, HTML, módulo, o nosso módulo aqui, Gender, e passar o parâmetro "-m", para criar também um arquivo de Migrate. Criou, beleza, veja que já parou de dar erro aqui, e a gente tem que lá então fazer ele passar pelo nosso teste. Antes de fazer passar pelo teste, vou rodar aqui, para ver que vai falhar, vou no Ctrl Alt F, para rodar todos os testes do arquivo, está falhando, realmente tem que falhar mesmo, porque veja, aqui está esperando uma coisa, tem outra, não tem o que, ele voltou, e a gente tem que lá implementar o nosso módulo, para ele passar pelos testes, ou seja, tem que respeitar o que o nosso teste mandou.

**[03:17]** Vamos lá ver aqui o nosso módulo de An. Então, primeira coisa, além de implementar essa TraceHasFactor, ele precisa implementar o software, o software, o software, o software, o software, o software, o software, o software,

---

← [Spies nos testes de unidade de genre](../m11-usecase-de-generos/f338-m11-a13-spies-nos-testes-de-unidade-de-genre.md) · [Modelagem da tabela de gêneros e relacionamentos](../m12-infrastructure-genres/f338-m12-a02-modelagem-da-tabela-de-generos-e-relacionamentos.md) →
