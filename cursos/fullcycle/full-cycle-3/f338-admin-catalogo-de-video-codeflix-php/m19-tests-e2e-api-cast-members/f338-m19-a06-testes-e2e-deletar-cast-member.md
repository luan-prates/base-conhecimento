---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Tests e2e Api cast members"
aula: 6
titulo: "Testes e2e deletar cast member"
duracao: "03:31"
status: transcrita
conteudo_id: 8159
video_id: "2b0caf04-7a5d-4e2c-a052-87bb35ada16e"
temas: []
---

# Testes e2e deletar cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Tests e2e Api cast members](f338-m19-tests-e2e-api-cast-members.md)

← [Testes e2e atualizar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a05-testes-e2e-atualizar-cast-member.md) · [Testar manualmente a api de cast member](../m19-tests-e2e-api-cast-members/f338-m19-a07-testar-manualmente-a-api-de-cast-member.md) →

## Transcrição

**[00:00]** Pra fechar aqui os nossos testes de Intuitive e Cache Members, o que ainda falta fazer? Testar a ação de Delete, que é de deletar um Cache Member. E Delete, novamente, tem duas coisas que a gente tem que verificar. Um quando eu passo um ID inválido, 809-404, e outro quando eu passo um ID válido, ou seja, um ID no Cache Member que realmente existe no banco, ele tem que remover ele. Remover ele, já que a gente faz a exclusão lógica através de software, o console Delete. Beleza, deixa eu copiar aqui de cima esse daqui, que é uma estrutura bem semelhante. Aqui vai ser o teste Delete Not Found, o verbo HTTP aqui, agora é um Delete JSON, não precisa passar nenhum dado no payload, e a gente passa um PID, um valor que não existe.

**[00:49]** Logo, tem que dar um 404. Logo aqui, passou, fácil. Deixa eu copiar esse outro aqui. Não tem validação, vai ser mais fácil fazer do zero. Onde eu vou verificar se realmente deletou. Então agora eu preciso criar um Cache Member para me conseguir deletar ele. Aqui no ID eu passo um ID válido. O status code tem que ser de NoContent, HTTP NoContent, que é justamente um 204, perfeito. E eu posso verificar se o registro realmente foi removido do banco.

**[01:36]** Como a gente faz isso? Passei this, asset, database, softs, soft list, sempre esqueço. Vou verificar se não está aberto. Cache Members, não existe mais, o registro é esse daqui. Passei o ID, é igual o Cache Member, ID. E vamos ver se realmente vai remover esse ID. Beleza, passou. E para encerrar com chave de ouro, vou rodar todos os testes desse arquivo. Passou certinho. E para tirar qualquer peso da consciência, vou rodar todos os testes de forma geral.

**[02:24]** Então, CTRL, ALT, L, que é o meu atalho. E hoje eu vou fazer uma alteração que eu acabei de fazer e não esqueci de fazer. Que é justamente o nosso Cache Member aqui. Eu vou colocar aqui o nosso, no Pillable, além desses caras aqui. Primeiramente fizemos o teste. Deixa eu abrir aqui o nosso Cache Member, Unit Test. Para poder inserir também aquela data de criação, que essa data de criação vem lá da nossa entidade. Então, Created App. Então, a gente pode preencher esse cara também. Se eu rodar aqui agora, nossos testes, vou rodar todos os testes aqui, tem uma falha. E tem que falhar mesmo, porque eu fiz uma alteração. Então, veja, está esperando uma coisa e tem outra. Ou seja, não está esperando isso aqui.

**[03:13]** Agora eu venho aqui, incluo o nosso Created App. Falo que este valor também pode ser preenchido. E rodo de novo, os testes. E tudo certo. Vida que segue, tudo ok. A gente vai fazer o nosso teste agora manual.

---

← [Testes e2e atualizar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a05-testes-e2e-atualizar-cast-member.md) · [Testar manualmente a api de cast member](../m19-tests-e2e-api-cast-members/f338-m19-a07-testar-manualmente-a-api-de-cast-member.md) →
