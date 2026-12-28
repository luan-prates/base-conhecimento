---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API de gêneros e testes e2e"
aula: 8
titulo: "Testar manualmente a api de gêneros com o postman"
duracao: "05:20"
status: transcrita
conteudo_id: 8047
video_id: "c2906e0b-9b1a-467a-828e-2726373f3a7a"
temas: []
---

# Testar manualmente a api de gêneros com o postman

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API de gêneros e testes e2e](f338-m14-api-de-generos-e-testes-e2e.md)

← [Api de deletar de gênero e mais testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a07-api-de-deletar-de-genero-e-mais-testes-e2e.md) · [Boas vindas ao módulo de castmembers](../m15-entity-cast-members/f338-m15-a01-boas-vindas-ao-modulo-de-castmembers.md) →

## Transcrição

**[00:00]** Finalmente, nós vamos fazer o nosso teste manual para verificar como ficou o nosso endpoint da nossa API de General, para verificar se todos os nossos testes passaram certinhos, se está tudo realmente ok, se a gente não faltou nenhum tipo de verificação no nosso projeto. Então agora a gente vai na prática. Eu vou utilizar aqui o Postman para fazer esses testes, você obviamente pode utilizar o Insonia, alguma extensão do VS Code, alguma extensão do próprio browser, enfim, o importante é que você teste agora. Então, bora lá. Vamos então com o Postman aberto aqui, lembrando que eu estou com o projeto aberto, ou seja, com o nosso projeto aqui, e um enigma histórico, porque eu já pego algum enigma histórico antigo, fica mais fácil a gente testar, porque aqui nos Readers, a gente já tem o concept com ApplicationJson, quando a gente está em ApplicationJson, isso ajuda bastante. Vamos usar um request do tipo Get para Generals, aqui, não tem nenhum erro, também não tem nenhuma falha, porque está tudo ok, e não tem nenhum dado, obviamente.

**[01:01]** Depois eu posso criar os coletores aqui também, fica mais fácil a gente fazer essa listagem, enfim. Vou entrar no nosso terminal, no .j, vou acessar o Pinter aqui, PHP, a edição Pinter, só para a gente gerar dados, vou pegar o nosso modelo de General, App, Models, General, Vector, vou criar aqui 100 registros, criou, beleza, é isso que eu preciso, volto aqui, listou para mim, veja que estou apenas 15, listou 15, 15 é a quantidade por page, vamos na página 1, seu número de page 2, vamos na page 2 agora, perfeito, perfeito, perfeito, primeiro item da página, o ant page, o total é 100, certinho, aí você pode testar filtros também, o que acontece, enfim, inclusive esse filtro a gente pode usar como cobertura nos próprios testes, aí você pode evoluir os testes, colocar mais filtros, pegar mais opções, cercar mais de opções de erro, ou seja, evitar o máximo possível de erros, mais testes, vou usar aqui o histórico, vou pegar a nova guia, agora vai ser um request do tipo port para general, vou mandar, beleza, está validando, certinho, eu não passei nem o meu nome, nem as categorias, então vem aqui no buddy, vou passar aqui o ral, o jason,

**[02:46]** vou passar o nome, meu jeremy, e vou passar as categorias id, aí esses id, deixa eu pegar as id das categorias, se eu tenho também, não tenho, vou gerar aqui algumas categorias, vou gerar apenas 10, beleza, deixa eu pegar uma id aqui, nem vou passar aqui de novo, eu já sei que existe essa categoria com essa id aqui, eu passo ele, beleza, mando enviar, deu certinho, retorna para meus dados como tem que ser, status code 201, então, estou listando, estou inserindo, vou recuperar uma categoria pelo id, deixa eu botar nesse get aqui, ligo ele de novo, uma categoria general pelo id, general, se é que eu passo a id do general, vou pegar esse próprio general que a gente acabou de criar aqui, com este id, vou passar um valor fake, ele vai retornar 404, 404, inclusive, o general, a mensagem, not found, maravilha, se eu passo um valor válido, retorna ele aqui para mim, então a mensagem está ok, a mensagem sim está ok, o cadastro está ok, agora vamos testar o nosso update, vou pegar esse push aqui, a reqüestra do tipo push, beleza, só que

**[04:28]** eu vou passar o id do nosso general, que eu vou atualizar, se eu passar um id em válido, ele vai dar um 404, no body, vou passar no nome, que é para atualizar, image update, e as categorias dele, passei um valor em válido, olha aí, o nome desse cara não existe, maravilha, se eu passo um valor em válido, ele atualiza, image update, maravilha, e para finalizar, vamos ver o nosso delete, agora eu pego o http delete, vou passar o id em válido, 404, não existe o general not found, se eu passo o valor em válido, 404 no content, está passando certinho, nossa API de general também está perfeita, então é isso aí, e bora para as próximas aulas.

---

← [Api de deletar de gênero e mais testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a07-api-de-deletar-de-genero-e-mais-testes-e2e.md) · [Boas vindas ao módulo de castmembers](../m15-entity-cast-members/f338-m15-a01-boas-vindas-ao-modulo-de-castmembers.md) →
