---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 9
titulo: "Implementando o método findById do gateway de categoria"
duracao: "02:38"
status: transcrita
conteudo_id: 11176
video_id: "7a70ac7d-1d76-47e0-8e6c-0a7e22d6eddc"
temas: []
---

# Implementando o método findById do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Testes integrados do método findById do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a08-testes-integrados-do-metodo-findbyid-do-gateway.md) · [Testes integrados do método findAll do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a10-testes-integrados-do-metodo-findall-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá seja muito bem-vindo a mais uma aula e na aula de hoje a gente vai implementar o findById que a gente deixou lançando uma exception. Então bora lá, o findById ele é bastante simples, é basicamente chamar o dis.categoryRepository.findById e aqui a gente vai colocar como final e aqui também faltou o final. E aí a gente vai usar o map para mudar para toCategory, simples assim. E agora a gente vai rodar os nossos testes e garantir que todos eles estão passando corretamente.

**[00:49]** Então bora lá. E sabe uma coisa que a gente não testou em nenhum momento? É com uma categoria deletada, o deletedJet, em nenhum momento a gente está usando ele. Deixa eu ver, deletedJet, e categoryWidth, id, pá pá pá. A gente poderia criar aqui uma categoria customizada, aulas, vamos criar aqui, sei lá, vamos pensar numa categoria aulas, lives e talks. Redundante, mas ok.

**[01:40]** Conteúdo, ao vivo, e a gente vai deixar de como deletedJet, active, false, deleted, pá. Redundante porque vamos supor que a gente criou com o nome errado, a gente queria trazer para lives, então ok, não é tão redundante assim. E a gente vai usar aqui no do getById aqui, talks, talks, tudo aqui é talks. De bora, vamos rodar o nosso getById de novo só para garantir que está tudo funcionando. E a gente já dá como encerrado, e a gente garante que o deletedJet também está sendo persistido e também está sendo recuperado corretamente. Aí, show de bola. É isso, então, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do método findById do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a08-testes-integrados-do-metodo-findbyid-do-gateway.md) · [Testes integrados do método findAll do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a10-testes-integrados-do-metodo-findall-do-gateway-de.md) →
