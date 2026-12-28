---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 1
titulo: "Boas-vindas ao módulo de repositórios do video"
duracao: "01:21"
status: transcrita
conteudo_id: 8831
video_id: "7b149e7b-4156-4a5b-8983-d45b556135ea"
temas: []
---

# Boas-vindas ao módulo de repositórios do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Interceptar a notification exception](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a13-interceptar-a-notification-exception.md) · [Criando o teste de integração do repositório de vídeo](../m28-repositorio-de-video/f338-m28-a02-criando-o-teste-de-integracao-do-repositorio-de.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo, seja muito bem-vinda ao módulo de repositórios. Nessa camada aqui, nesse módulo em si, a gente vai então criar o nosso teste e a implementação do repositório, para verificar se tudo acontece certinho. O repositório aqui de vídeo é bem complexo, diferente dos outros que foi bem simples, esse daqui envolve vários processos, como por exemplo, a gente vai receber informações para fazer o lançamento man-to-man, então teremos também upload de arquivos que a gente tem que persistir esses dados, o processo de persistência também em muitos casos acontece em duas etapas, a gente vai ter que simular depois, eventualmente, bugs, então a gente vai ter que trabalhar com eventos para simular bugs, para ver como se comporta a parte de transecting, essa parte de simulação de bugs em si, a gente pode deixar para o próximo módulo, quando a gente for fazer o teste de integração entre o user case e o repositório, eu poderia fazer simplesmente um teste de integração, simplesmente pegando o user case, aí o user case já conseguiria entrar no repositório, mas eu prefiro fazer bem delicadamente mesmo, ou seja, em cada nível, então a gente vai fazer um teste de integração diretamente no repositório e depois a gente sobe o nível e faz o user case, que pega novamente o repositório, então se eventualmente a gente fez uma cobertura de teste aqui, que não pegou tudo, na camada de cima, quando a gente fizer um teste de integração do user case, vai pegar, então é isso aí, e bora para as nossas próximas aulas.

---

← [Interceptar a notification exception](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a13-interceptar-a-notification-exception.md) · [Criando o teste de integração do repositório de vídeo](../m28-repositorio-de-video/f338-m28-a02-criando-o-teste-de-integracao-do-repositorio-de.md) →
