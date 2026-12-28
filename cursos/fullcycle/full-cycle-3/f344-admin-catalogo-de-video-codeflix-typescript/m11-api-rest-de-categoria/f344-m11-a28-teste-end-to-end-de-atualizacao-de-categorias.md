---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 28
titulo: "Teste end to end de atualização de categorias"
duracao: "05:29"
status: transcrita
conteudo_id: 11797
video_id: "a3ac4be8-988f-4397-bffe-449bf2dcb27f"
temas: []
---

# Teste end to end de atualização de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Teste end to end de listagem de categorias](../m11-api-rest-de-categoria/f344-m11-a27-teste-end-to-end-de-listagem-de-categorias.md) · [Aplicando cobertura de código no projeto](../m12-cobertura-de-codigo/f344-m12-a01-aplicando-cobertura-de-codigo-no-projeto.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando essa saga aqui do nosso CodeFix, ou seja, de mim, do catálogo. O último teste de end-to-end que nós vamos ver aqui da nossa API é em relação à atualização. A atualização é muito semelhante à criação também. Então, a gente vai ter que avaliar ali os dados, como eles estão sendo atualizados, e aqueles erros lá quando eu passo uma request inválida ou quando tem uma regra de domínio que vai ser invalidada e vai acabar resultando também num 422. Então, bora ver aqui o nosso teste. Vamos pegar aqui os cenários que a gente tem. Então, eu tenho o UpdateCategory com o patch e dentro dele tem o erro quando a gente está passando o id inválido, um erro que eu esqueci.

**[00:54]** Tem o 422 quando a request é inválida e quando eu tenho lá um erro de domínio, mais a validação de categoria. Então, a validação do id, a mesma coisa que a gente viu lá na exclusão e no pegar uma categoria, se eu passar um uid válido que não existe, que não corresponde a uma categoria, ele vai retornar um 404. Se eu passar um uid inválido, vai ter a validação lá do parseUid no controller, no parseUid lá do parâmetro. Quando a request é inválida, aqui a gente está usando mais uma vez as fixtures, então eu tenho aqui quando... Ele não conseguiu pegar? Por que ele não foi... Ah, foi direto agora.

**[01:41]** Então, aqui eu tenho os cenários. Eu já tinha falado que a gente poderia incluir também aqui o nome da categoria como não sendo uma string, que seria um outro cenário válido. Incluir é o de menos, agora fica bem simples. Então, como a gente vai ter um objeto de objetos, faço aqui a conversão por array certinho, que vai ter o label e o value, como a gente fez lá na criação, então se passa... Eu até não mostrei. Vamos rodar os testes aqui. A gente acaba tendo todas as descrições dos testes que estão sendo executados, como a gente já sabia antes. Então, vê ali o 422, enviou os dados, esperou, a mesma coisa.

**[02:29]** Aqui tem as regras de domínio, tem a única lá que a categoria pode extrapolar os 255. Então, o mesmo sistema, verifica-se também o 422. E para o caso do update, aqui a diferença em relação à criação, que a gente sempre vai ter que criar uma categoria antes, então, eu estou iniciando, apesar que a gente até poderia colocar esse StartApp, eu coloquei por Describe, não tem problema, poderia colocar ele global também. Então, aqui pega-se o Arrange, o repositório que a gente está acessando aqui, inclusive, eu posso até mudar esse nomezinho para App Helper, para ficar melhor.

**[03:17]** Então, peguei o repositório, crio aqui a minha categoria, não importa muito os dados que estão sendo gerados. Fiz o insert. Aí, faço a chamada, patch, enviando os dados, espero 200, aí a gente vai avaliar se tem o data lá no nível da resposta no primeiro nível, depois se tem os campos, aí eu tenho que pegar a categoria atualizada, estou jogando ela para o Presenter para a gente poder fazer a comparação dos dados. Então, eu estou fazendo tanto a comparação, se eu ser realizar essa categoria atualizada diretamente é igual, e pegando também os dados esperados. Aqui, eu tenho que tomar o devido cuidado, porque às vezes na fixture de update, eu posso não ter colocado, por exemplo, se eu não alterei a descrição, a descrição tem que se manter da mesma forma, então, aquela lógica que a gente já tinha feito, se eu tiver a descrição, inclusive, deixa eu pegar aqui o testinho de integração, aqui do update, seria interessante, no caso da descrição, como tem o NULL, melhor seria assim, e aqui, categoria update, para evitar, porque a gente pode estar querendo ver se a descrição realmente é NULL, então, vamos só rodar aqui mais uma vez.

**[04:51]** Beleza, show de bola. Então, aqui a gente coloca ali o expected, do que está esperado, e aqui a gente consolida os nossos testes, tudo passando aqui, e tem alguma coisa que... Espera aí. Deixa eu rodar de novo. Show de bola. Então, temos todos os nossos testes passando, finalizando aqui os testes end-to-end. A gente vai dar outros prosseguimentos aqui na nossa aplicação, mas a gente vai discutindo isso nas próximas aulas. É isso aí, e até a próxima.

---

← [Teste end to end de listagem de categorias](../m11-api-rest-de-categoria/f344-m11-a27-teste-end-to-end-de-listagem-de-categorias.md) · [Aplicando cobertura de código no projeto](../m12-cobertura-de-codigo/f344-m12-a01-aplicando-cobertura-de-codigo-no-projeto.md) →
