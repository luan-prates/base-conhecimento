---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API de gêneros e testes e2e"
aula: 6
titulo: "Api de atualizar de gênero e testes e2e"
duracao: "06:54"
status: transcrita
conteudo_id: 8045
video_id: "f9d0a927-6ada-404b-a903-0d2d41e837fd"
temas: []
---

# Api de atualizar de gênero e testes e2e

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API de gêneros e testes e2e](f338-m14-api-de-generos-e-testes-e2e.md)

← [Api de listagem de gênero e testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a05-api-de-listagem-de-genero-e-testes-e2e.md) · [Api de deletar de gênero e mais testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a07-api-de-deletar-de-genero-e-mais-testes-e2e.md) →

## Transcrição

**[00:00]** Então agora vamos ver a nossa próxima implementação, o próximo teste e tudo mais que é o nosso de update. Então vamos testar agora este recurso. Vamos criar aqui o nosso teste primeiro. Finalmente nós vamos testar a nossa not found, ou seja, onde eu vou passar uma id inválida para editar. Neste teste a gente não tem nenhum January no banco, então eu vou simplesmente validar isso, ou seja, passar um valor feito. Então eu faço um false, exatamente como a gente fez aqui. Agora eu faço um put JSON.

**[00:53]** Passando um valor inválido. Neste put JSON o primeiro parâmetro é o RL, ou seja, o RI. E o segundo é os dados. E o terceiro é o src, que é o que eu estou pensando usar. Vou passar aqui o payload inválido. Ou seja, na verdade eu vou passar o payload válido para passar pelas validações. Então eu vou passar o name. Meu name. E eu vou passar as categorias. Para eu passar as categorias, eu vou inserir as categorias. Se eu for pegar onde eu já criei elas aqui. Porque a minha ideia é que passe pelas validações.

**[01:38]** Depois a gente vai testar também as validações. Então eu vou passar tudo que é obrigatório passar. Eu pego apenas o ID. Então beleza, vai passar pelas validações. Mas o nosso ID aqui é fake. Perfeito. Então o status vai ser not found. Eu poderia verificar a estrutura, mas não precisa verificar a estrutura. O que importa para a gente é o status. Mesmo que a vetorna assinou o content ali, o status de 204 já estaria valendo. De 404 estaria valendo. Se eu rodar, obviamente não vai passar. E não tem que passar mesmo, porque a gente não implementou.

**[02:25]** Vamos injetar aqui a nossa classe de validação. Nosso update. Vou colocar aqui o suffix request, mas como no nosso site eu não coloquei. Então eu não vou colocar aqui também não. Se eu criei essa classe. Vem no meu terminal. Onde a gente vê o nosso update Java. E autorize a status nas regras de validação. Vou obrigar a informar o name. E as regras aqui vão ser bem semelhantes. Vou criar um categorista aqui.

**[03:11]** O nosso de stored error. Vou copiar aqui. O nome vai ser o empréstimo muito obrigatório. O executive. Você pode obrigar a informar o executive. Para ativar ou desativar. Na realidade o executive aqui a gente não vai mudar ele. Então nem vou obrigar a informar esse cara. Mas o categorista eu vou obrigar a informar ele. Já vou validar aqui. Beleza. Aqui a gente só atualiza o name. E também a gente está atualizando as categorias. Beleza. Aqui eu já estou validando agora. Vamos gerar aqui o nosso use case. O nosso update Java use case. E aqui no nosso use case.

**[04:03]** A gente já tem o nosso arquivo execute. Aqui a gente vai passar o nome de Joe. Que é o nosso de Update Input de Joe. Onde eu passo o ID. O ID a gente tem um parâmetro ID aqui. Eu passo o name. É um novo nome que eu estou atualizando. Então aqui eu pego o nosso thread name. E eu passo as categorias. Ou seja. Categories. IDs. A gente pega aqui do nosso parâmetro categorias. IDs. Aqui é uma reta. Tudo validadinho. Tudo certinho.

**[04:49]** Beleza. Vamos agora abrir o use case. Uma vez que atualizou. Basta simplesmente afirmar isso. Retorno aqui um new. General resource. Passando o nosso resource. Se eu passo um valor inválido para o ID. Nosso use case. Não nosso use case. Nossa camada de infra lá. Os repositórios. Vai estourar a nossa sede do not found. E está tudo certo. Vamos testar primeiramente o nosso not found. Opa. Categories. IDs. Deu um erro de validação. Erros. Categories. IDs.

**[05:35]** O nosso dado aqui em payload está errado. Eu passei categorias. Categories. IDs. Agora sim. Vou duplicar esse cara aqui. Eu deixei as categorias. Agora eu tenho que inserir um gênero válido. Aqui eu passo um ID válido agora. Ou seja, vou editar esse cara aqui. Passo o nome para ser atualizado. Passo as categorias dele. E perfeito.

**[06:25]** Agora tem o status OK. E eu vou testar a estrutura também. A estrutura. Vamos ver. E eu vou testar a estrutura também. A estrutura. Ele vai me retornar aqui. Essa estrutura. Com os dados que está lá. ID, nome e executive. O modo aqui está passando certinho. Está tudo OK também.

---

← [Api de listagem de gênero e testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a05-api-de-listagem-de-genero-e-testes-e2e.md) · [Api de deletar de gênero e mais testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a07-api-de-deletar-de-genero-e-mais-testes-e2e.md) →
