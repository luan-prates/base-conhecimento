---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 6
titulo: "Criando repositório em memória de Categoria"
duracao: "03:02"
status: transcrita
conteudo_id: 11503
video_id: "0f52bc84-ae35-4c40-b7d2-a4e6809acd02"
temas: []
---

# Criando repositório em memória de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Testando abstração do repositório em memória](../m05-categoria-repositorio/f344-m05-a05-testando-abstracao-do-repositorio-em-memoria.md) · [Criando interface de repositório para buscar personalizados](../m05-categoria-repositorio/f344-m05-a07-criando-interface-de-repositorio-para-buscar.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continua a nossa saga aqui no nosso CodeFlix, nossa admin do catálogo. Agora que nós já temos a nossa abstração de repositório em memória testado, tudo bonitinho, vamos agora criar o repositório em memória de categoria. Eu quero só consolidar ali, porque pela primeira vez a gente vai ter a pasta infra e é interessante ver essa representação sendo desenvolvida no projeto. Então, essa aula vai ser bem simples, na verdade. A gente tem aqui a nossa pasta categória com domém, então nós vamos ter o infra aqui também. E rimou, né? Eu tinha colocado errado nas aulas, o meu DB devia estar dentro de infra, né? Então, vamos ver. Foi bom que eu dei uma olhada.

**[00:46]** Aqui agora está certinho. Então, a gente vai ter a mesma representação, nós vamos espelhar a mesma coisa. Aí a gente cria aqui o categoria em memória. A gente deixar claro, porque o repositório, posso ter repositório para armazenar em memória, para poder armazenar em outros lugares. Aí .repository.ts Beleza. Então, agora o que a gente vai fazer aqui é um export categoria em memory repository que vai estender do nosso repositório em memória. E lembre-se que esse repositório exige dois generics. A gente está começando a trabalhar com generics, é um conhecimento muito importante.

**[01:42]** Então, aqui eu tenho que importar a categoria e o id dela, que é o uid. Ele vai exigir aqui que eu implemente aquele get entity e aqui a gente retorna a categoria. Beleza. É isso que a gente precisa fazer. Deixa eu ver se está tudo certinho aqui. Maravilha. Aqui no momento eu não tenho, em questão de testes, eu poderia até criar um teste só pra ver se esse cara, isso aqui a gente não pode negligenciar. Se você quiser criar um teste unitário pra ver se isso aqui está retornando categoria, ótimo, porque você garante que tem que retornar a categoria.

**[02:36]** O teste dá mais segurança, mas aqui nesse caso eu nem vou fazer essa testagem, porque a gente vai acabar utilizando ele em determinados momentos com os casos de uso, então a gente já vai saber se isso aqui vai dar certo. Porque esse get entity vai ser usado em dois lugares aqui, pelo menos. Maravilha pessoal. Então, vamos seguindo a nossa saga. É isso aí. E até a próxima.

---

← [Testando abstração do repositório em memória](../m05-categoria-repositorio/f344-m05-a05-testando-abstracao-do-repositorio-em-memoria.md) · [Criando interface de repositório para buscar personalizados](../m05-categoria-repositorio/f344-m05-a07-criando-interface-de-repositorio-para-buscar.md) →
