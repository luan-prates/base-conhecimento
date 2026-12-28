---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 11
titulo: "Adicionando os Includes ao teste do Insert"
duracao: "02:54"
status: transcrita
conteudo_id: 10300
video_id: "73d7a7c6-86ce-4387-ba82-c2123b2586c1"
temas: []
---

# Adicionando os Includes ao teste do Insert

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando os valores das imagens e dos vídeos no Insert](../m17-videos-repository/f336-m17-a10-testando-os-valores-das-imagens-e-dos-videos-no.md) · [Implementando o update simples](../m17-videos-repository/f336-m17-a12-implementando-o-update-simples.md) →

## Transcrição

**[00:00]** Opa! Fala, meus amigos. Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, agora a gente vai só fechar aquele probleminha ali que a gente viu, né? A gente veio aqui e, poxa, media not to be null, mas está indo null. A gente até olhou e está. A gente está inserindo certinho. Então, o problema, com certeza, vai ser dos includes, mas aí a gente faz aqui focada essa aula só para resolver. Vai ser uma aula bem curta até, porque no nosso teste com as mídias, a gente tem aqui getValueDividedWithAllProperties, belezinha. Aí a gente inseriu esse cara que tem a mídia, que a gente alterou. E aqui a gente estava fazendo com findAsync, né? Mas agora a gente vai precisar fazer um pouquinho diferente. Aqui, em vez de findAsync, vai ser firstValueDefault. A gente vai ter que passar aqui agora uma função de criteria aqui, o critério, né?

**[00:47]** Que vai ser vídeo, a entidade, né? Vai ser quando o vídeo.id bater com o nosso exampleVideo.id que a gente mandou. Aqui ele está reclamando porque... Vamos só entender o que ele está... Ah, tá, é o desse async, né? FirstValueDefaultAsync, belezinha. E aqui ainda vai dar o erro, só que aí o que a gente faz? Dá o include, né? Para ele incluir outra entidade aqui, né? Aí a gente coloca primeiro o nosso mídia, né? E a gente também dá o include para ele incluir o nosso... Você já entendeu que esse carinha sem id, etc, são outras tabelas, né?

**[01:32]** São outras entidades diferentes dos ValueObjects, que a gente já conseguiu trabalhar com eles aqui mesmo, ok? Então, vamos lá. A gente poderia trabalhar como se fosse um ValueObject também ali, né? Colocar o mídia.id, colocar direto na tabela. Mas até a modelagem do banco fica melhor a gente fazer dessa maneira que vai quebrar as duas tabelinhas separadas, belezinha? Então, aqui a gente dá o include mídia e o include também, né? Trilho, ok? E vamos lá então. Agora vamos ver como que ele vai se comportar aqui. E, belezinha, né? Deu certinho agora. Trouxe, de fato, né?

**[02:17]** Só faltava a gente dar o include nesses carinhas. Ele já trouxe, de fato, o nosso trailer e nossa mídia que ele não estava trazendo antes. Bom, essa aula foi curtinha, foi só para a gente finalizar. Então, aqui, se a gente olhar, a gente fechou todo o method in search, né? E nas próximas aulas a gente vai andar um pouco mais rápido, né? Porque aí vai ser o update, a build delete, e vai andar um pouco mais rápido porque quase tudo que a gente precisava de fazer de setup, de seeding, de dados, a gente já fez aqui nessas primeiras aulas. Nas próximas a gente só vai encaixando as coisas ali e fazendo os testes, beleza? Obrigado por estar comigo mais uma aula. Até a próxima. Valeu. Abração.

---

← [Testando os valores das imagens e dos vídeos no Insert](../m17-videos-repository/f336-m17-a10-testando-os-valores-das-imagens-e-dos-videos-no.md) · [Implementando o update simples](../m17-videos-repository/f336-m17-a12-implementando-o-update-simples.md) →
