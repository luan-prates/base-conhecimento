---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Cast members"
aula: 5
titulo: "Criar e testar o repositório de cast member"
duracao: "07:16"
status: parcial
conteudo_id: 11444
video_id: "b951b451-510c-4bba-b4c7-7850ea84f6b5"
temas: []
---

# Criar e testar o repositório de cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Cast members](f339-m16-cast-members.md)

← [Criar e testar o use case de listar vários cast members](../m16-cast-members/f339-m16-a04-criar-e-testar-o-use-case-de-listar-varios-cast.md) · [Teste de integração de cast member](../m16-cast-members/f339-m16-a06-teste-de-integracao-de-cast-member.md) →

## Transcrição

> A legenda da plataforma termina em 03:34 de 07:16. O restante está pendente.

**[00:00]** Então, continuando aqui, o que a gente vai fazer agora? Justamente o repositório. Então, nós começamos novamente pelos testes. O Identity Unit. Vou pegar, obviamente, de categoria ou de genre. Tanto faz. E a gente tem aqui o nosso infra. Posso copiar essa pastinha aqui inteira? Vou copiar aqui. Aí eu venho aqui no Identity Cast Member. E não pesta. E a gente criou o nosso castMemberRepositoryUnitTest. Beleza! E a gente aparece com esses dois padrões. Onde tiver... até agora.

**[00:50]** O castMember. Onde tiver. O castMembers. Só um detalhe aqui nesses índices. Porque, se eu não me engano, o índice de castMember é castMembers. Outra vez com o nosso arquivo de dump. E a gente tem que nos testar esse dump aqui. Ver aqui. castMembers, com underscore. Então, tem que usar esses pequenos detalhes. A gente espera que retorne com esse índice. Beleza! O castMemberRepository está dando erro, porque esse cara não existe ainda. A gente vai criar ele.

**[01:36]** Problema! Fazendo o findAll. A gente tem aqui o nosso... findAll também, quando retorna zero. Testar no exception. E aqui, esse findOne. Já tem que ser um valor real, né? Então, o nosso teste aqui não bate no Elasticsearch. Está certo. castMembers. Simplesmente mocando aqui. Inclusive, a gente mocou aqui o nosso Elasticsearch.

**[02:22]** Então, o id está ok. Um id aleatório. Confira. Aqui a gente está simulando o retorno. O retorno vai retornar um id. Não retorna isso aqui. É retorno infinitivo. Pode ser um ou dois. Não tem executivo. E o createAt. Aqui a gente valida se está retornando os valores certinhos. E o type. Para verificar se retornou um valor igual a um. Beleza! Não tem executivo. Ok.

**[03:10]** Acho que foi bem simples. Agora vamos criar esse repositório real. Obviamente não vai existir, porque é a class not found. No Elasticsearch. Em categorias. Tem que ir em infra. Copiar a pasta de infra de novo. castMember e dar um test. Nomeio aqui o nosso arquivo. castMember. e

---

← [Criar e testar o use case de listar vários cast members](../m16-cast-members/f339-m16-a04-criar-e-testar-o-use-case-de-listar-varios-cast.md) · [Teste de integração de cast member](../m16-cast-members/f339-m16-a06-teste-de-integracao-de-cast-member.md) →
