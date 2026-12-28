---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 41
titulo: "Setup para os testes do use case DeleteVideo"
duracao: "10:28"
status: parcial
conteudo_id: 9978
video_id: "9c386bc1-da7a-4376-9025-5beceaf1c037"
temas: []
---

# Setup para os testes do use case DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste para garantir que no caso de rollback apague apenas arquivos enviados no momento](../m16-videos-use-cases/f336-m16-a40-teste-para-garantir-que-no-caso-de-rollback.md) · [Testando o fluxo feliz do DeleteVideo](../m16-videos-use-cases/f336-m16-a42-testando-o-fluxo-feliz-do-deletevideo.md) →

## Transcrição

> A legenda da plataforma termina em 06:38 de 10:28. O restante está pendente.

**[00:00]** Opa! Fala pessoal, sejam muito bem-vindos e muito bem-vindas a mais uma aula. E nessa aula aqui, a gente vai partir então para o nosso próximo use case. Se a gente pega aqui os testes, está tudo passando. Os nossos testes desde o Create Video, bastante testes a gente fez. Também aqui os nossos testes ali do Upload Media, bastante testes também. E agora a gente vai partir para o Delete ali, o Delete Video. Que vai ser quando eu, bom, quero gratar né. O próprio nome já fala tudo aí. Então vamos criar aquela estrutura base. Vou só minimizar tudo aqui. Vamos lá nos testes primeiro né. Testes Unitários. O nosso Application. Vídeo. E vamos criar a estrutura base aqui para o Delete Vídeo. Ok. Delete. Vídeo. E aí no Delete Vídeo a gente vai ter aquele mesmo, aquela mesma sequência de itens que a gente tem ali né.

**[00:50]** Vai ser o Delete Vídeo Teste. Delete. Vídeo. Teste. Ok. Belezinha. Vamos voltar lá. Também Delete Vídeo Teste Fixer. Delete. Vídeo. Teste. Fixer. Delete Vídeo Teste Fixer. Ok. Vamos ver o que é essa galera. Esse carinha aqui ele vai herdar do nosso Vídeo Base Fixer. Vídeo Base. Vamos pegar ali no outro e soltar. Vamos Create Vídeo.

**[01:36]** Teste Fixer. Vamos pegar aqui. Ele herda o Vídeo Teste Fixer Base. Ok. Vídeo Teste Fixer Base. Perfeito. Esse cara vai ter que ser public né, porque ele vai entrar lá no construtor. A gente vai criar aqui também o nosso Public Class, que vai ser o Delete Vídeo Teste Fixer Collection. Delete Vídeo Teste Fixer Collection. E esse cara aqui, ele vai herdar do I Fixer Collection. Opa, Collection Fixer na verdade né. Com o nosso carinha aqui embaixo. Esse carinha aqui passando aqui no nosso Generex.

**[02:24]** E boa. Delete Vídeo Teste Fixer. Ok. Delete Vídeo Teste Fixer Collection. Delete Vídeo Teste Fixer. Belezinha. É isso que a gente precisava. Só colocar aqui como Collection Definition. Collection Definition. Name of. Opa. Name of. E aí, nome do item aqui. Ok. Deixa eu só ver. Ah tá, faltou. Esse cara. Ok. Bom, aqui então o Setup da Fixer. Tá ok até então. Vamos lá para o nosso teste. Delete Vídeo Teste né. Aqui a gente pode colocar esse cara como Public.

**[03:09]** Já que ele vai carregar os testes né. A gente quebra a linha entre esses dois caras. Remover tudo isso aqui. Ah, perfeito. Esse cara aqui, a gente já coloca que ele vai receber a Collection. Name of. E a gente coloca o nome da Collection aqui. Belezinha. A gente já coloca o nome do item aqui. O nome da Collection aqui. Belezinha. A gente já sabe que ele vai ter também a Fixer aqui né. Private. Video Only. Nossa Fixer. Que vai ser chamada somente Fixer. E o nosso Constructor né. Acho que a gente vai precisar fazer ali por cima né. Aqui.

**[03:54]** Ctrl. Generate Constructor. E coloca esse cara aqui. Bom. Até aqui tudo certo. Perfeito. Private. Video Only. Delete Vídeo Teste. Fixer. Aí colocou as Fixers. Beleza. Aqui a gente pode colocar o Expression mesmo por enquanto. Bom. Acredito que a gente vai trabalhar com aquele modelo que a gente trabalhou no último. Então a gente não precisa ficar recriando todos os mocks do nosso Use Case etc. Então a gente pode fazer aqui já um Setup. Mas vamos continuar né. Vou criar aqui primeiro já a assinatura do primeiro né. Do Site. Que vai ser. De fato né. O Memoc do Delete Vídeo né. Que é o teste do caminho feliz ali. Delete. Delete Vídeo.

**[04:40]** Ok. Além disso também. A gente vai ter aqui o nosso Trait. Trait. E o Trait a gente vai carregar aqui. Application. Delete. Vídeo. Traço. Use Cases. Opa. Use Cases. Perfeito. Então bora lá. Seção Public. Por enquanto Void. E Delete Vídeo. Delete. Vídeo. E aí vai executar aqui. Perfeito. Até então. Bom. Só para fechar o Setup. Pensando aqui. Vamos voltar então ao Body. Tá. E vamos fazer igual a gente fez da última vez. Pensando no Delete né.

**[05:26]** A ação de deletar. A gente sabe que a gente vai precisar do repositório. Para deletar de fato. A gente vai precisar do Agent Of Word. Né. Para a gente ir e deletar também do. Quer dizer. Na verdade para a gente comitar a deleção ali que a gente fez. Né. E também a gente vai precisar do Storage né. Para a gente. Também remover o. O que estava no Storage. Mas por enquanto a gente vai trabalhar. Somente com. Com o Delete mesmo. Depois a gente trabalha com a parte do Storage. E uma segunda parte né. Primeiro vamos começar. Com o Delete do banco. Então vamos lá. A gente sabe que a gente vai ter aqui então. Private. Read Only. Que vai ser o nosso Use Case né. Que ele vai ser um. Delete. Opa.

**[06:11]** Delete. Vídeo. Que vai ser o nosso Underline. Isso. Ok. E aqui. A gente sabe que a gente vai precisar também do. Use Case. Né. E vamos colocar aqui já. Algumas carinhas que a gente sabe. Vai ser também o. French Assertions. Então vamos lá. French Assertions. Outra carinha também que a gente sabe que a gente vai precisar. Vai ser. Choosing. Vai ser. Cycle. Portflix. Né. .Catalog. .Application. .Use Cases. .Catalog.

---

← [Teste para garantir que no caso de rollback apague apenas arquivos enviados no momento](../m16-videos-use-cases/f336-m16-a40-teste-para-garantir-que-no-caso-de-rollback.md) · [Testando o fluxo feliz do DeleteVideo](../m16-videos-use-cases/f336-m16-a42-testando-o-fluxo-feliz-do-deletevideo.md) →
