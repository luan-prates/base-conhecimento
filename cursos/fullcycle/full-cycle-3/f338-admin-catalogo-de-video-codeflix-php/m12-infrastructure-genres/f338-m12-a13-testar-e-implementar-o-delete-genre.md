---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 13
titulo: "Testar e implementar o delete genre"
duracao: "06:11"
status: transcrita
conteudo_id: 8032
video_id: "dde0b00f-39c6-4edd-ab43-4b04d3334ae5"
temas: []
---

# Testar e implementar o delete genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Testar exception notfound update genre](../m12-infrastructure-genres/f338-m12-a12-testar-exception-notfound-update-genre.md) · [Iniciando com os testes de integração de usecase](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a01-iniciando-com-os-testes-de-integracao-de-usecase.md) →

## Transcrição

**[00:00]** Então agora nós vamos implementar o delete, o delete do nosso general. Vamos abrir aqui o nosso teste primeiramente. Beleza, vamos implementar aqui o nosso delete. Atornei o unit test. Vai ficar mais fácil. Aqui é o nosso app, repositor, general e repositor, agora sim. Vamos lá no final, tem bastante teste nesse arquivo aqui. No teste delete vai ser bem simples. Primeiramente nós vamos persistir algo no banco. Antes de fazer qualquer teste.

**[00:53]** Aí a gente poderia fazer aqui o teste not found. A gente pode fazer, é interessante ter isso também. Embora, vamos considerar que o nosso user case, embora tenha teste, até mesmo para garantir isso, que o user case realmente é o nosso find by id. Você já vai passar para cá algo que realmente existe. Na realidade o delete não. O delete ele simplesmente passa o id. Então é importante testar o nosso exception. Vou testar primeiramente o exception. Vou fazer aqui um teste delete not found. Aqui ó, expected, expect, exception, not found, exception. O jeito é passar o id, mas enfim. Aqui vamos pegar o repositor, o repositório, tomar o método delete e vou passar um valor fade.

**[01:43]** Ou seja, um general que não existe. Então ele tem que ser esse exception. Se for rodar não vai passar e não tem que passar mesmo. Não passou, beleza. Vou abrir ainda o nosso repositor. O nosso general. Relocuente repositor. Vamos implementar aqui o nosso delete. Deixe-me terminar aqui porque não tem nenhum retorno, beleza. A gente vai fazer esse retorno agora. Também não tinha avançado o nosso if. Mesmo isso daqui ó. Por ora só vai ter que dar um pulo para parar de dar erro aqui. Beleza, retorno que a gente passa o id, o general.

**[02:31]** A gente resolve falar aqui o general not found. Só isso. Com essa coisa de dar um erro aqui, acho que é esse code que está zoado mesmo. Não tem erro aqui. Deixe-me ver por que. Está certo. Com esse code o id está bem zoado. Roda aqui, passou. Beleza. Mesma lenda, ele deu certo. Vamos ver se o nosso exception caso não exista. E agora a gente vai passar uma categoria, ou seja, um general que realmente existe. Vamos ter aqui um teste real. Então para fazer isso, vou criar um novo no banco. Eu preciso de um novo general.

**[03:23]** Agora vou passar um general que realmente existe. E a gente pode utilizar aqui o próprio soft delete. Ou seja, aquela sessão de soft delete. Vou abrir aqui mais uma categoria só para lembrar qual que foi mesmo. Soft delete. E temos aqui uma sessão para verificar se foi deletado. Soft delete, delete, delete. Eu estou utilizando simplesmente o retorno atual. Mas em caso eu possa verificar se realmente foi deletado o banco. Diz que eu vou usar um cobertor até maior ainda. Então é um teste para isso. Então aqui a gente faz um assert.

**[04:12]** Soft. Delete. Então eu vou verificar se na tabela de generals realmente foi deletado o banco. Vamos pegar esse general aqui. Vamos pegar o IT por exemplo. Que é o único. Aqui eu estou garantindo que realmente fez a exclusão via software. Ou seja, via software. Exclusão lógica, dando uma suíte aqui. Perfeito. Eu também vou pegar o response. Porque é um retorno que ficou falso. Para saber se ele retorna true. Indicando que realmente deletou. Return this. Assert true.

**[04:58]** Response. O próprio response aqui é um return true. Deixa eu ver se é isso mesmo. É. O próprio response vai retornar true. Se eu rodar o teste vai passar porque aqui já está retornando true. Mas eu não tenho nenhuma implementação. Diz que eu vou fazer uma implementação real agora. Então eu faço. GenBB. Delete. Roda o teste de novo. E. Não passou. Vou ver por que. Ele encontrou. Vou ver o que ele está falando. Ele encontrou esse registro.

**[05:48]** Olha aqui. Ele tentou não encontrar. Porque não existe esse registro. Mas sim existe esse registro. É um faulto. Então não fez notSoftElite. Ah tá. Coloquei notSoftElite. É. Roda de novo. E. Voilá. Passou. Então está certinho.

---

← [Testar exception notfound update genre](../m12-infrastructure-genres/f338-m12-a12-testar-exception-notfound-update-genre.md) · [Iniciando com os testes de integração de usecase](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a01-iniciando-com-os-testes-de-integracao-de-usecase.md) →
