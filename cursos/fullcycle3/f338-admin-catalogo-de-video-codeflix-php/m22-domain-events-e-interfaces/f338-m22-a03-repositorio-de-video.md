---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Domain Events e Interfaces"
aula: 3
titulo: "Repositório de video"
duracao: "03:42"
status: transcrita
conteudo_id: 8377
video_id: "0d8909e6-3c86-45ff-a6e8-2ac7288b352b"
temas: []
---

# Repositório de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Domain Events e Interfaces](f338-m22-domain-events-e-interfaces.md)

← [Evento do domínio de video](../m22-domain-events-e-interfaces/f338-m22-a02-evento-do-dominio-de-video.md) · [Boas vindas ao módulo de use case de video](../m23-use-cases-video/f338-m23-a01-boas-vindas-ao-modulo-de-use-case-de-video.md) →

## Transcrição

**[00:00]** Exatamente como a gente fez nos módulos anteriores, onde nós criamos ali o repositório, ou seja, a interface do repositório. Então, agora o que é que nós vamos fazer? A gente vai fazer isso, porém mudando um pouquinho a dinâmica, porque a gente criou uma abstração das entidades. Eu vou mostrar na prática como vai funcionar. Então, vou aqui dentro de source, dentro de core, com main. Aqui dentro de repositório, nós temos todos repositórios de Cache Member, de categoria, de gênero, e agora a gente vai criar também de vídeo. Mas, eu vou fazer de uma maneira diferente, porque se a gente olhar no nosso vídeo, ele estende a entidade vídeo. Ou seja, ele estende dessa entidade abstrata aqui. Logo, ele é uma Entity. E qual que é a dinâmica então? Eu vou pegar qualquer um aqui, por exemplo, de gênero, já que todos são bem semelhantes.

**[00:50]** Vou salvá-lo aqui com o nome de Entity Repositório Interface. Repositório Interface. Mudo aqui o nome para Entity. E onde estiver gênero, eu mudo aqui para Entity. Vai ficar bem genérico. Ao invés de ter gênero, eu mudo para Entity. Mudo aqui, Entity, Entity ID, Order, beleza. Tudo certo. Então, a gente criou aqui uma interface genérica. E qual que é a grande ideia agora? Eu vou vir aqui agora e criar uma nova interface, que é a interface do repositório de vídeo.

**[01:36]** Então, eu vou criar aqui um vídeo. Repositor. Interface. Vou copiar aqui o namespace desse aqui, para estar certinho. Vídeo. Repositor. Interface. E, como os nossos repositórios aqui têm uma dinâmica bem semelhante, ou seja, agora eu posso simplesmente fazer esse cara daqui e implementar o nosso Entity Repositório Interface. Vou implementar. Desculpa, implementar não, vai expander.

**[02:28]** Pronto. Só isso e nada mais. E agora, como o nosso vídeo vai ter uma coisa específica, por exemplo, eu vou ter um recurso que eu vou, por exemplo, trabalhar com, por exemplo, vou trocar apenas a mídia. Então, eu venho aqui e vou criar algo bem genérico. Public. Function. Update. Mídia, onde eu vou receber o próprio vídeo, para atualizar a mídia. No caso aqui, eu posso passar a Entity, já que meu vídeo é uma Entity. Só isso e nada mais. E aqui eu vou falar também que ele me retorna a entidade atualizada. Perfeito. Então, feito isso, agora a nossa entidade aqui de vídeo está pronta. E se eu já tivesse feito essa mesma implementação lá nos outros modos, mas aqui eu queria justamente mostrar esses níveis, você pode trabalhar de várias abordagens, todas estão corretas, cada um vai de cada case, mas perceba que se a gente tivesse criado todas as nossas outras entidades tendendo a nossa entidade abstrata genérica, a gente poderia ter feito essa mesma linha aqui para os outros também.

**[03:30]** Mas ficou legal, está tudo certo. A gente tem agora várias opções de frente para você analisar os canais que mais faz sentido. E é isso aí, e bora para a nossa próxima aula.

---

← [Evento do domínio de video](../m22-domain-events-e-interfaces/f338-m22-a02-evento-do-dominio-de-video.md) · [Boas vindas ao módulo de use case de video](../m23-use-cases-video/f338-m23-a01-boas-vindas-ao-modulo-de-use-case-de-video.md) →
