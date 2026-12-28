---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 13
titulo: "Teste de integração atualizar video"
duracao: "03:28"
status: transcrita
conteudo_id: 8843
video_id: "20f66e17-c396-426e-99bb-164b337ab3b1"
temas: []
---

# Teste de integração atualizar video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste de integração atualizar video not found exception](../m28-repositorio-de-video/f338-m28-a12-teste-de-integracao-atualizar-video-not-found.md) · [Teste de integração atualizar vídeo e sincronizar ids](../m28-repositorio-de-video/f338-m28-a14-teste-de-integracao-atualizar-video-e-sincronizar.md) →

## Transcrição

**[00:00]** Então agora a gente vai fazer o nosso teste onde a gente vai verificar se realmente alterou no caso no banco, ou seja, fez realmente o update. Então a gente já fez o teste para verificar se realmente está estourando a Septium quando passa um ID inválido e agora a gente vai duplicar esse cara daqui, isso aqui já é um outro teste e eu vou verificar se realmente vai atualizar, então agora eu vou fazer um teste de update mesmo. Então a gente não espera isso daqui, então eu vou criar uma entidade. Na realidade aqui eu vou criar uma no banco, para atualizar os dados do banco de acordo com essa daqui. Então eu vou criar aqui o nosso vídeo DB, eu pego o nosso módulo, vou criar um registro no banco e vou atualizá-lo conforme esses dados daqui.

**[00:47]** Então beleza, agora que eu passo o nosso vídeo, deixa eu ver uma coisa aqui, ficou errado. Aqui no update a gente simplesmente passa a entidade, aqui eu estou passando, inclusive nesse aqui, eu não preciso passar esse fake value, aqui eu vou simplesmente passar uma entidade com um ID que não existe no banco e não existe, então beleza, aqui nesse momento ele quer me devolver um ID, concorda comigo? Quando a gente cria um novo objeto na nossa entidade de vídeo, ele devolve pra gente um ID que vai ser posteriormente persistir no banco, nesse caso esse ID ainda não existe no banco, então quando eu passo aqui o nosso update, vai retornar um notified, porque esse ID não tem no banco. E aqui está tudo ok, vou fazer esse teste aqui de novo, só para encarar a consciência.

**[01:33]** E deixa eu ver aqui então, agora eu vou passar pra esse cara aqui um ID que existe, que no caso é o ID que a gente acabou de persistir no banco, mas é de válido. Então como que eu passo um ID pra entidade? Eu passo um ID, ele é um objeto de valor, então eu passo o meu ID, passando aqui esse ID. Beleza? Então agora eu estou passando um ID válido, posso passar o createAt, não tem problema, embora não muda nada pra gente aqui, eu posso passar, então um createAt, beleza, simplesmente um objeto de valor também, não um objeto de valor, mas ele é um DateTime, que poderia ser um objeto de valor sem problema, vou fazer um newDateTime, passando aqui o createAt.

**[02:20]** Então logo eu estou passando agora a entidade com valores válidos, ele vai atualizar, me devolva a entidade, aí eu posso já verificar se no banco atualizou para o valor correto. Ok, eu faço um assertDatabase, verifico se na tabela de vídeos tem esse ID lá, eu sei que vai existir, porque eu inseri ele aqui, mas o que eu posso verificar, se existe algo com o título, com o título que eu coloquei aqui, pra verificar se realmente alterou os valores que eu mandei. Não existe algo com o título do teste, tem que ter, porque até então o valor, o título lá vai ser outro. Esse mesmo aqui, eu posso fazer esse teste antes de atualizar e depois. Vamos verificar, existe algo com o título, esse título que eu inseri aqui, sim, aí depois o título vai ser este.

**[03:11]** Perfeito. Com dois testes, esse aqui ficou meio desnecessário, porque a gente sabe que existe, começa o apregante aí, que vai realmente ter atualizado, passa aqui e passou. Então veja que o nosso teste funcionou com sucesso.

---

← [Teste de integração atualizar video not found exception](../m28-repositorio-de-video/f338-m28-a12-teste-de-integracao-atualizar-video-not-found.md) · [Teste de integração atualizar vídeo e sincronizar ids](../m28-repositorio-de-video/f338-m28-a14-teste-de-integracao-atualizar-video-e-sincronizar.md) →
