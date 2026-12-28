---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "CI"
aula: 6
titulo: "Fazer o merge do processo de ci para a branch main"
duracao: "02:01"
status: transcrita
conteudo_id: 11416
video_id: "206c049e-f5a9-4530-b6b8-2ef6a081d7e8"
temas: []
---

# Fazer o merge do processo de ci para a branch main

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [CI](f339-m14-ci.md)

← [Corrigindo os bugs no processo de ci](../m14-ci/f339-m14-a05-corrigindo-os-bugs-no-processo-de-ci.md) · [Boas-vindas ao módulo](../m15-genre/f339-m15-a01-boas-vindas-ao-modulo.md) →

## Transcrição

**[00:00]** O que que a gente vai fazer agora que é bem importante também, a gente vai pegar todas as alterações que a gente fez na nossa branch CI, fazer o merge dela na nossa branch main, rodar os testes local e deixar a nossa CI em produção rodar também pra verificar se tá tudo certo. Vamos fazer isso. Então aqui, vou mover pra minha branch main, então git checkout main, pronto, tá na nossa branch main, vou rodar os testes agora, php artisan test, opa, tudo passando bonitinho, maravilha, agora vou usar o merge, git merge CI, pronto, então trouxe pra cá todas as alterações, rodar o teste novo, php artisan test, inclusive ver a nossa cobertura de teste, vou ver a merge, perfeito, veja que nossa cobertura de teste realmente tá 100%, muito bom e todos os testes continuam passando.

**[01:03]** Agora eu posso subir isso pro nosso GitHub, git plus origin main, perfeito, e se eu volto aqui então, olha a nossa branch main, ela já tem essas atualizações. Aqui pro nosso workflow, e como já rodou esse workflow aqui, ou seja, não fez nenhuma alteração sem investir, só fez o merge, aí não rodou de novo, mas eu poderia vir aqui e rodar de novo só pra ter certeza que tá tudo certo. Enfim, então a gente tem a nossa pipeline de CI configuradinha aqui no GitHub e aqui nós estamos utilizando já o Elasticsearch, onde ele sobe esse serviço, esse container e a nossa aplicação faz o dump, ou seja, importa os dados que a gente precisa fazer os testes pra dentro do Elasticsearch e depois a gente vai lá e faz a comunicação com ele.

**[01:53]** Então com isso a gente conseguiu fazer um mock do Elasticsearch dentro do próprio nosso processo de CI. Então é isso aí e bora pra próxima aula.

---

← [Corrigindo os bugs no processo de ci](../m14-ci/f339-m14-a05-corrigindo-os-bugs-no-processo-de-ci.md) · [Boas-vindas ao módulo](../m15-genre/f339-m15-a01-boas-vindas-ao-modulo.md) →
