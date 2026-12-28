---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 18
titulo: "Consertando erro no use case de processar o video"
duracao: "04:03"
status: transcrita
conteudo_id: 12191
video_id: "36a101b3-c19e-4000-aadb-7975a55c902b"
temas: []
---

# Consertando erro no use case de processar o video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Terminando regra de negócio de completar o video](../m26-rabbitmq/f344-m26-a17-terminando-regra-de-negocio-de-completar-o-video.md) · [Dicas sobre testes nos consumidores](../m26-rabbitmq/f344-m26-a19-dicas-sobre-testes-nos-consumidores.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuamos a saga aqui no nosso CodeFix, assistindo o catálogo. Vamos resolver aquele erro que aconteceu na última aula. Na verdade, é um erro dentro do use case, não tem nada a ver com o consumidor. É apenas uma linhazinha, vocês não imaginam o que era. Talvez você já tenha visto durante as aulas, eu não tinha visto ainda, exatamente porque não tem teste. O teste é muito importante para que a gente valide comportamentos básicos. E eu até pensei, a primeira coisa que a gente passa na cabeça é, tem alguma coisa maior que está acontecendo ali, e, na verdade, era um errinho simples. Vamos lá para o VS Code. E era aqui, no momento de ver que o campo era vídeo, o que estava aqui era trailer. Por isso que ele criava o trailer, colocava ali como completed e deixava lá o vídeo.

**[00:49]** Então, vamos fechar esse nosso teste aqui. Eu vou acabar gerando um novo vídeo qualquer. Então, ele já está atribuído aqui para poder testar. Então, a gente consegue vir aqui para o MySQL e executar aqui o SQL. Ele tem lá o vídeo, ou melhor, não tem vídeo nenhum, porque a gente não fez nenhum upload ainda. Então, tem que voltar para cá e agora fazer o meu upload. Pronto. Então, nós vamos ter o nosso upload de vídeo ali feito, ele está pendente. E agora eu venho aqui para o meu RAPTMQ.

**[01:41]** Vamos abrir aqui. 15.672. Aí, aqui, na fila em questão, vamos fazer a publicação da mensagem. Eu copiei. Na verdade, eu não copiei corretamente aqui o código. Vamos andar para lá. Foi bom que eu incluí aqui no README. Só pego aqui. Só pegar essa partezinha aqui. Inclusive, eu posso colocar aqui em cima na JSON. Eu copio para cá. E copio para cá também.

**[02:40]** Mensagem publicada. Agora, vamos olhar aqui. Bom, não aconteceu o que está faltando aqui. Eu coloquei alguma coisa errada? Espera aí. Ah, como o completed aqui na mensagem estava errado. Então, eu já vou aproveitar e copiar a mensagem correta para ficar aqui no repositório, se precisar reusar de novo. Já está aqui. Pronto. Então, vamos lá no MySQL.

**[03:30]** Está aí, ó. Completed, com mpeg e dash, com o caminho tudo bonitinho. Aqui é o encoded location que a gente recebeu. E a gente fecha aqui o arco da nossa última regra de negócio, que faz parte ali do nosso core business. Então, estamos aí com o consumidor consumindo a mensagem depois de todo esse processo. Terminamos essa parte. Mas ainda a gente tem coisas para poder fazer aqui no README Q. Então, vamos evoluindo na nossa saga. É isso aí e até a próxima.

---

← [Terminando regra de negócio de completar o video](../m26-rabbitmq/f344-m26-a17-terminando-regra-de-negocio-de-completar-o-video.md) · [Dicas sobre testes nos consumidores](../m26-rabbitmq/f344-m26-a19-dicas-sobre-testes-nos-consumidores.md) →
