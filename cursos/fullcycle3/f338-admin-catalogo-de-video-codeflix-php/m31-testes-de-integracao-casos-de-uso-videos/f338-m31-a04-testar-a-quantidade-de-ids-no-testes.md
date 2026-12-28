---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 4
titulo: "Testar a quantidade de ids no testes"
duracao: "01:56"
status: transcrita
conteudo_id: 8997
video_id: "4c78758b-2b91-4f54-b51b-28fa5b591c36"
temas: []
---

# Testar a quantidade de ids no testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Teste de integração de criação de vídeo](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a03-teste-de-integracao-de-criacao-de-video.md) · [Testar use case com arquivos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a05-testar-use-case-com-arquivos.md) →

## Transcrição

**[00:00]** Continuando o nosso teste aqui agora, a gente já viu que funcionou de primeira, algo difícil de acontecer quando a gente está fazendo testes assim. A gente validou que quando, por exemplo, eu mandei um DTU de entrada, que a gente tem o nosso DTU que eu passo para o nosso use case, mandei ele com informações com valores X. Ele me devolveu esses mesmos valores, o response? Devolveu. Tem que devolver. Então está certo. Segue a vida. Segue em paz. Agora o próximo passo, a gente pode validar as categorias. Eu poderia ficar sem resolver as mesmas categorias, poderia ser, ou simplesmente a quantidade, tanto faz. Porque o repositório em si, eu praticamente tenho bastante segurança que deu tudo certo porque a gente já fez todas as validações possíveis lá. Então em relação a isso eu estou tranquilo. Obviamente você pode ficar, eu mandei a categoria X, Y e Z.

**[00:46]** Ele me devolveu essas mesmas categorias, o array, ou seja, faço o compare do array. Os dois batem? Bate. Então bateu, beleza. No caso aqui eu vou simplesmente verificar a quantidade, mas fica a seu critério, descer um nível a mais e verificar, ou seja, ir mais a fundo e verificar isso também. Então aqui eu vou fazer um dias assert count, ver se o compadre vai me ajudar aqui, se não ajudar não tem problema. E a quantidade aqui, eu vou pegar 3, eu posso pegar o 3, eu poderia fazer o count também. Qual que é a quantidade? Tem que ser lá no input categorias e eu verifico se a quantidade que está retornando aqui, que é um array iterável, bate, vou dar um ctrl alt F e passou. Agora eu vou fazer o mesmo teste aqui, tanto para genres, eu pego o nosso genres e castmembers.

**[01:42]** Ctrl alt F e voilá, passou também. Então essa é outra validação, outro pontozinho que a gente acabou de pegar, que é bem importante também. Então é isso aí, e bora para a próxima aula.

---

← [Teste de integração de criação de vídeo](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a03-teste-de-integracao-de-criacao-de-video.md) · [Testar use case com arquivos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a05-testar-use-case-com-arquivos.md) →
