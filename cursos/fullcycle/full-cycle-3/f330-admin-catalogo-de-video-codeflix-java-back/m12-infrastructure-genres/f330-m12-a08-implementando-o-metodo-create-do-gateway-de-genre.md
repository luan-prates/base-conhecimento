---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 8
titulo: "Implementando o método create do gateway de genre"
duracao: "01:42"
status: transcrita
conteudo_id: 8795
video_id: "4d1e6968-d187-44e8-8feb-88f93015e0e0"
temas: []
---

# Implementando o método create do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Testes integrados do método create do gateway de genre](../m12-infrastructure-genres/f330-m12-a07-testes-integrados-do-metodo-create-do-gateway-de.md) · [Testes integrados do método update do gateway de genre](../m12-infrastructure-genres/f330-m12-a09-testes-integrados-do-metodo-update-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o método save, o método create do nosso Gateway, então bora lá, uma aula mais rapidinha vamos aqui abrir o genera mais SQL Gateway, a gente precisa basicamente injetar o nosso repositório aqui, então private val generarepository foi de bola, vamos usar a IDE para criar um construtor já com ele, aqui a gente pode colocar objects requires non-null para garantir que a gente está injetando corretamente, e aí aqui por o final agenra a gente vai criar, então basicamente disso, repository.save genera jpa entity from agenra e depois chamá-lo to aggregate, como este método do repository, ele é o mesmo para salvar quanto para alterar, o mesmo de create, insert, update, a gente vai extrair para um novo método chamado save mesmo, pra gente reutilizar esse cara tanto aqui no create quanto no update quando formos implementar, não vamos implementar agora, a gente vai implementar depois que fizermos o TDD bom, é isso, está criado, vamos voltar lá no nosso teste para garantir que os testes estão passando, ou se tem algum problema então em tese agora todos os nossos testes deveriam passar, todos estão passando corretamente e TDD é vida, espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Testes integrados do método create do gateway de genre](../m12-infrastructure-genres/f330-m12-a07-testes-integrados-do-metodo-create-do-gateway-de.md) · [Testes integrados do método update do gateway de genre](../m12-infrastructure-genres/f330-m12-a09-testes-integrados-do-metodo-update-do-gateway-de.md) →
