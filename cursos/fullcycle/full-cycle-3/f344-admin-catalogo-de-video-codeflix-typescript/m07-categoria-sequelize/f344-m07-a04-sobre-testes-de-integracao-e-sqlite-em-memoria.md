---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 4
titulo: "Sobre testes de integração e sqlite em memória"
duracao: "03:28"
status: transcrita
conteudo_id: 11538
video_id: "bcfa0828-972f-4a51-aa16-9f3d7c0c53ee"
temas: []
---

# Sobre testes de integração e sqlite em memória

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Criando testes para o model de categoria](../m07-categoria-sequelize/f344-m07-a03-criando-testes-para-o-model-de-categoria.md) · [Criando repositório sequelize de categoria - parte 1](../m07-categoria-sequelize/f344-m07-a05-criando-repositorio-sequelize-de-categoria-parte-1.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua a nossa saga aqui no nosso CodeFlix, nosso admin do catálogo. Eu quero falar agora sobre esses testes de integração, que a gente começou a fazer esses testes de integração, mas não é simplesmente assim, ah, vamos fazendo aqui e é partes integradas do software. Eu quero deixar claro também o uso do SQLite, porque a gente vai agregar e não direto o MySQL. A gente volta mais uma vez lá para a nossa pirâmide de testes. Os testes de integração é esse meio da pirâmide aqui, que a gente vai testar partes do software, enquanto lá no teste de unidade, é uma definição interessante que se tem, inclusive o Martin Fowler fala que quando você tem banco de dados, você tem testes de integração, porque você pode ter um teste de unidade que você está testando várias partes do software, mas esse teste, ele acaba sendo isolado ali, porque você não tem que configurar nenhum agente, principalmente externo, ele é muito rápido também.

**[01:09]** Mas quando a gente sobe aqui um pouquinho mais, então ele fica um pouco mais lento, obviamente, porque tem o banco de dados, ele fica mais integrado, porque a gente agora está testando ali uma coisa na programação com o banco de dados. E utilizar o ORM vai ser muito bom nos testes de integração, porque normalmente os ORMs, eles trabalham com múltiplos bancos de dados, sem que você mude o seu mapeamento. Então, a gente acaba tendo aqui o nosso model de categoria, que ele está sendo usado no SQLite, mas ele pode ser usado também dessa mesma forma no MySQL, não muda nada. Então, como a gente quer mais rapidez aqui nesses testes de integração, nós podemos usar o modo SQLite em memória, que ele cria o banco de dados inteiramente na memória RAM, a memória RAM é muito mais rápida que no disco, então o I.O., sendo feito diretamente na memória RAM, vai acelerar muito mais os nossos testes.

**[02:12]** Isso não significa, necessariamente, que você vai fazer todos os testes da sua aplicação com SQLite em memória. Mas não tem como usar um SQLite em memória para algum contexto do projeto. Mas, em algum ponto aqui do projeto, a gente vai ter que testar com MySQL, a gente não pode subir esse software sem ter rodado algum teste para ver como funciona com MySQL, mas a gente pode, basicamente assim, teste de integração, usar sempre SQLite. Se tiver alguma situação específica, aí eu coloco ali o MySQL, e lá para frente a gente vai ver também políticas que vão ajudar a gente a usar o MySQL em testes de forma mais otimizada. Então, vai ser sempre isso aqui que a gente vai fazer, em memória, acelerando bastante.

**[02:58]** A gente vê aqui, eu estou usando o Docker com o WSL, ao fazer a execução aqui dos testes, deixa eu executar tudo de novo, ele nem faz nem cócega, né? Na verdade, a cócega maior que está na compilação e tal, e o teste iniciar. O teste é muito rápido, quando agregar banco de dados, aí vai ficar mais lento. Então, pessoal, vamos direto na nossa saga, é isso aí, e até a próxima.

---

← [Criando testes para o model de categoria](../m07-categoria-sequelize/f344-m07-a03-criando-testes-para-o-model-de-categoria.md) · [Criando repositório sequelize de categoria - parte 1](../m07-categoria-sequelize/f344-m07-a05-criando-repositorio-sequelize-de-categoria-parte-1.md) →
