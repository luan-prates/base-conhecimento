---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 11
titulo: "Testar e implementar o usecase de deletar genre"
duracao: "08:25"
status: parcial
conteudo_id: 7947
video_id: "bee52745-1b4c-4ce9-80fb-295181eaf9c5"
temas: []
---

# Testar e implementar o usecase de deletar genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [Criar implementação do update usecase](../m11-usecase-de-generos/f338-m11-a10-criar-implementacao-do-update-usecase.md) · [Testar e implementar o usecase de deletar genre parte 2](../m11-usecase-de-generos/f338-m11-a12-testar-e-implementar-o-usecase-de-deletar-genre.md) →

## Transcrição

> A legenda da plataforma termina em 05:17 de 08:25. O restante está pendente.

**[00:00]** Então, agora vamos criar o nosso use case de deletar o novo general. Então, para isso, vamos começar pelo nosso teste. Posso criar o teste de forma manual ou posso copiar de algum outro que já existe. Vamos ver que vem de testes, unit, dentro de use case, general. Vou pegar qualquer um do outro aqui. Por exemplo, o nosso de listagem, que é o mais simples. Ctrl-Shift-S E renovo ele aqui para delete general use case unit test. Vou botar aqui o nome, ok. E eu vou utilizar esse mesmo input aqui que vai receber o ID do use case para deletar, ou seja, do general que é para deletar.

**[00:48]** E no output, vai ser um diferente. Vou deixar simplificado aqui. O nosso DTO de saída vai estar dentro de general, delete, com o nome de general, delete, general, output DTO. Como nesse namespace vai ter esse cara aqui, então vou deixar importando dessa forma. Tá certo o nome da class. O nosso general vai estar, ou seja, o nosso use case vai estar dentro de core, use case, general, com o nome de delete, general, use case.

**[01:38]** Vamos fazer o nosso teste de delete. Vou gerar um ID. Vou marcar uma entidade. Nossa entidade não precisa ter nada disso. Na realidade, eu vou zerar tudo isso aqui para a gente começar novamente. Esse é o nosso TDB de sessão. Então temos o nosso class de teste, podia ter criado do zero ali, não tem problema. Só que já facilitou para a gente os inputs, namespace, etc. Vou criar aqui o nosso use case. O nosso use case de delete vai estar dentro desse namespace.

**[02:26]** Nele a gente vai injetar aqui o repositor. Então eu tenho que marcar o nosso repositor. Deixa eu pegar o nosso list, só para adiantar, para não ficar recriando morte e tudo mais. Então eu vou marcar aqui o repositor. Tem que importar esse TDB class. Injeta até aqui. Nada, eu dou um rando no espaço, deixa eu importar de novo. E no repositor interface. Perfeito. O que o nosso repositor vai ter? Para deletar, a gente vai utilizar o findById. FindById. Vai retornar para a gente a nossa entidade.

**[03:14]** A gente vai ter que mostrar a entidade também, não tem como fugir. FindById. Vamos executar o nosso moque de entidade. Vou pedir algum outro lugar aqui. O nosso moque da entidade, moqueEntity. Entity. O que o findById vai retornar? A entidade.

**[04:11]** Estou machinando a coisa errada. Vou fechar aqui para não confundir. Está dando fim, porque eu não copiei o moque da entidade. Vou pegar aqui o moque da entidade. Este. Update, por exemplo. Agora sim. Vou destacar o método como eu fiz aqui também. Fica legal. MoqueEntity, perfeito. Aqui o nosso findById, a gente retorna a nossa entidade que a gente mocou.

**[04:58]** MoqueEntity. A gente tem que passar o seu id. Vamos gerar o seu id então. Clica em o id. Mostra o que é feitinho. Pega o seu id. Id.

---

← [Criar implementação do update usecase](../m11-usecase-de-generos/f338-m11-a10-criar-implementacao-do-update-usecase.md) · [Testar e implementar o usecase de deletar genre parte 2](../m11-usecase-de-generos/f338-m11-a12-testar-e-implementar-o-usecase-de-deletar-genre.md) →
