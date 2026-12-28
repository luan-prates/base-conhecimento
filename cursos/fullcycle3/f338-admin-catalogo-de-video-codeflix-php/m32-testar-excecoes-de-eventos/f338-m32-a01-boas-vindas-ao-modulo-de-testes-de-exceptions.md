---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testar exceções de eventos"
aula: 1
titulo: "Boas-vindas ao módulo de testes de exceptions"
duracao: "02:02"
status: transcrita
conteudo_id: 9142
video_id: "932d0ee9-5644-4715-9c06-8bb5c669d28c"
temas: []
---

# Boas-vindas ao módulo de testes de exceptions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testar exceções de eventos](f338-m32-testar-excecoes-de-eventos.md)

← [Teste de integração de casos de uso de paginar vídeos com provider](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a19-teste-de-integracao-de-casos-de-uso-de-paginar.md) · [Criar stu system under test](../m32-testar-excecoes-de-eventos/f338-m32-a02-criar-stu-system-under-test.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos, sejam muito bem-vindas. Esse módulo, assim como todos os outros, ele é bem importante porque ele testa agora exceções. Por exemplo, quando eu tentava fazer upload de arquivo, se tiver algum exception no meio do caminho, ele está resetando o meu banco de dados para deixar sem registro os orphans, ou seja, a gente está testando também o nosso processo de rollback, o nosso transaction está se comportando. Quando a gente trabalha ali com DDD, com Cliniac, enfim, a gente espera que aquela transaction, que são aquelas operações que ele passa ao passo, que é persistido ali, seja tudo em uma única transaction. Então, se a gente tiver qualquer exceção no caminho, ele tem que fazer aquela transaction e volta exatamente como estava antes daquela operação. É o que a gente vai testar agora. Então, por exemplo, tentei fazer upload de arquivo, teve falha, fez rollback no banco, nosso processo de rollback realmente está funcionando, então a gente vai testar isso.

**[00:47]** Tentei mandar um evento, ou seja, aquele evento que a gente manda lá para o outro microserviço, e por qualquer motivo ele, por exemplo, foi lá e estourou um exception. Ele está fazendo rollback, então isso a gente tem que testar. Todas essas operações a gente tem que testar, isso é algo extremamente importante. E esse módulo aqui, ele vai ser específico para a gente testar essas exceptions. Inclusive, essas exceptions a gente pode testar também a nível de teste unitário, por exemplo. É até interessante testar, mas não vou chegar a testar, porque o teste de integração já vai garantir o comportamento que a gente precisa. E, por exemplo, estourou uma exception na camada de repositório. O nosso use case, ele está travando esse exception ou ele está deixando subir? Então, veja que a gente poderia testar isso. E, por exemplo, a gente tem os nossos eventos.

**[01:32]** Lá a gente simplesmente mockou o retorno como exception. Eu poderia mockar como se tivesse estourado um exception. Seria algo válido, seria algo que pode acontecer. Aí o que eu poderia fazer? Eu poderia verificar se eu não estou enfiando um bloco try ali, e não deixando esse erro subir, porque se eu não deixo o erro subir, está errado. Mas, enfim, de qualquer forma agora no nosso teste de integração a gente vai testar esses eventos, verificar como que realmente está ficando, e, de certa forma, vamos testar no banco para verificar se não tem registros órgãos. Algo extremamente importante. Então é isso aí, e bora para a nossa próxima aula.

---

← [Teste de integração de casos de uso de paginar vídeos com provider](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a19-teste-de-integracao-de-casos-de-uso-de-paginar.md) · [Criar stu system under test](../m32-testar-excecoes-de-eventos/f338-m32-a02-criar-stu-system-under-test.md) →
