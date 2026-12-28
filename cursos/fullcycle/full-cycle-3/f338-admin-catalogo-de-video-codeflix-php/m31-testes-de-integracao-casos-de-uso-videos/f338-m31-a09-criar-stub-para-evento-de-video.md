---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 9
titulo: "Criar stub para evento de vídeo"
duracao: "02:08"
status: transcrita
conteudo_id: 9002
video_id: "292db533-b41d-432e-926f-38374a3c67e4"
temas: []
---

# Criar stub para evento de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Criar stub para upload de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a08-criar-stub-para-upload-de-videos.md) · [Criar-base-de-testes-do-caso-de-uso](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a10-criar-base-de-testes-do-caso-de-uso.md) →

## Transcrição

**[00:00]** Então, da mesma forma que a gente criou o stub para simular o processo de upload de arquivo, a gente tem que criar também o que vai simular o nosso processo do nosso Event Manager Interface. Por que? Dessa forma que está aqui hoje, a nossa parte de events ainda não está implementada lá na nossa camada de infra, mas quando ele estiver, toda vez que eu dar o seu teste, ele vai mandar esse vídeo que a gente acabou de fazer o upload aqui, mandar lá para o microencoder, o microencoder vai tentar processar isso, enfim, vai dar uma série de erros. Então, o que a gente faz? Tem um stub para simplesmente simular isso. Eu vou criar um stub que vai implementar essa interface daqui. Então, vamos lá onde está o nosso stub, está dentro de testes, dentro de stubs, vou criar aqui um novo stub, chamar de videoEventStub e vou definir o namespace, o namespace é testestubs, class, videoEvent, ele vai implementar a interface, a nossa videoEventCamadaInterface, uma vez que implementou ela, precisa ter todos os matches, vamos ver se o compadre vai ajudar aqui, tem apenas o matchPath, ele não faz nada e perfeito.

**[01:15]** Então, veja, a gente já tem o stub agora que vai simular esse processo, ele nunca vai efetivamente agora utilizar aqui o nosso, essa é a nossa base para não confundir, a gente tem que trabalhar no teste, no teste novo, onde é features, core, video, mas create, e aqui, ao invés de injetar agora a interface, ou a classe concreta, a gente injeta o nosso videoEventStub, importe ele aqui e pronto, vou dar o teste novo e continuar passando o processo. Para ter encargo de consenso, vou dar todos os testes, ctrl alt L e vamos ver, funcionou perfeitamente.

---

← [Criar stub para upload de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a08-criar-stub-para-upload-de-videos.md) · [Criar-base-de-testes-do-caso-de-uso](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a10-criar-base-de-testes-do-caso-de-uso.md) →
