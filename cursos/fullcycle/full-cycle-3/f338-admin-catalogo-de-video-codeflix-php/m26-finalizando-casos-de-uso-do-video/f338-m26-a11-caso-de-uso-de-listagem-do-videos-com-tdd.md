---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 11
titulo: "Caso de uso de listagem do videos com tdd"
duracao: "09:56"
status: transcrita
conteudo_id: 8740
video_id: "b23a10cd-5530-434a-a096-2bbf5ebf1a77"
temas: []
---

# Caso de uso de listagem do videos com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Criando o caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a10-criando-o-caso-de-uso-de-listagem-do-videos-com.md) · [Finalizando o caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a12-finalizando-o-caso-de-uso-de-listagem-do-videos.md) →

## Transcrição

**[00:00]** Continuando o nosso use case, o nosso teste unitário, o ciclo de TDD, do nosso use case de listagem de vídeos, algo que eu vou fazer, até pensei em um nome melhor pra esse cara aqui ó, então ao invés de chamar de list video, já que eu estou testando a paginação, vou chamar de paginate, por que não? Mudei aqui, já está dando erros, agora o que eu tenho que fazer, tenho que vir no próprio use case, mudo o namespace e, obviamente, F2 aqui e renomeio aqui, perfeito, ficou melhor, na minha opinião, acho que ficou mais interessante, ficou num paginate. Ficou mais claro, ficou mais nítido, justamente como o Ancobel fala, a arquitetura, por isso a esfera já está bem gritante, mas assim, a estruturação também ficou gritante, acho legal dessa forma. Beleza, então agora, eu vou falar aqui lá no nosso use case, precisa ter um método, ESEC, ESEC, a ideia é porque não tem, vamos buscar aqui o ESEC, se eu rodar aqui, obviamente vai falhar, não tem o ESEC, e por conta do TIMES ali também, do SPACE, vamos buscar o nosso método ESEC, veja que já parou de dar erro aqui, pronto, parou de dar erro.

**[01:13]** Próximo passo, já vou definir o que é de entrada, vou ter um parâmetro INPUT e eu vou mocar a nossa entrada, se eu desejar criar um nil do nosso DTO de entrada, não tem problema, eu não estou testando o comportamento dele, mesmo que um DTO só tenha atributos públicos, daria certo também, mas vamos continuar na mesma pegada, vou ter um método que vai fazer um MOC do INPUT DTO, e vamos criar esse nosso método, ele faz um MOC, o nosso DTO de entrada vai se chamar justamente, paginate, como é que eu coloco o nome dos outros DTOs, só pra gente seguir a mesma estrutura de DTOs, deixa eu ver aqui onde ele está já, meu nome do recurso, INPUT, beleza, então paginate, INPUT, vídeo, DTO, e aqui eu vou passar os valores dele, então deixa eu definir o namespace desse nosso DTO, o namespace dele vai ser usecase, dentro de vídeo, dentro de paginate, aqui dentro de paginate vamos ter nossos DTOs, eu coloco este cara aqui, agora vamos criar lá este DTO exatamente onde eu defini, onde

**[02:54]** vai ficar ai, vai ficar dentro de source, core, dentro de paginate, vou criar aqui um novo arquivo, DTO, com o nome de INPUT DTO, vou colocar o namespace dele, definido aqui, e aqui eu vou definir quais são os parâmetros de entrada, aqui no caso são aqueles filtros, deixa eu pegar aqui de algum outro, por exemplo, pegar aqui do nosso próprio castmember, DTO de castmember, DTOs, tem DTOs dentro de usecase, castmembers, list, aqui, eu posso receber um filtro opcionalmente, a ordem, qual pagina, e um total per page, perfeito, só estou dando a inflação que esse parâmetro INPUT não existe, agora vamos fazer passar, e aqui eu tenho que marcar também, já que eu estou marcando o nosso DTO de entrada, tem que passar esses valores, que é isso daqui, eu posso passar um filtro, uma desk, uma pagina, e

**[04:40]** total per page, pronto, DTO marcado, DTO de entrada, e para fazer passar pelo teste, agora aqui, eu venho, e crio o nosso DTO de paginação, paginate input DTO, com o nome de input, e aqui já para de dar erro, para de acusar o erro aqui, beleza, se quiser testar, comenta o nosso once, roda os testes do arquivo, e tem um erro, vamos ver por que, o nosso paginate, deixa eu ver se não importei em algum lugar, acho que estou aqui, se importei esse cara, vou rodar de novo, o erro aqui está sendo em namespace, então, query use video paginate list videos use case, então, query video paginate DTO, aqui está errado, está faltando um DTO, ok, vou abrir o cara, o namespace dele está certo, cor, paginate DTO, certo, isso aqui, e, paginate DTO, paginate input DTO, o nome está certo, o nome do arquivo

**[06:41]** também está ok, aqui no exec está ok, o namespace, beleza, e aqui no teste também está ok, e, deixa eu ver de novo, deixa eu ver aqui por que, onde está o erro, o erro está na linha 25, é neste cara, está faltando um return, agora sim, coisa tão simples e pega a gente, e está passando, maravilha, já defini a nossa entrada, já vou definir a saída também, então, para a saída, eu vou ter um paginate output, perfeito, paginate output, o paginate output é diferente, perceba que o DTO tem propostas diferentes, de acordo com a intenção do sistema, e agora é que eu faço uma validação real, então faço aqui um asterisk instanceof, e verifico se isso, o retorno, o response, ele é do tipo DTO output, se eu rodar aqui agora, obviamente vai falhar, tem que falhar mesmo, falhou, maravilha,

**[08:33]** vamos escalar o nosso DTO de saída, aqui dentro de DTOs, vou criar aqui o nosso novo arquivo, vai ser o de output, vai ser o paginate input, vai ser o paginate output, extensão .pqp, vou mudar o nome para output, vou deixar o constructor vazio, só para você passar pelo teste, esse é o propósito do TDD, é o mais simples possível, já mudei a assinatura, vou clicar aqui que vai retornar um output, cortei, perfeito, e agora aqui o retorno, o new paginate output, só para passar pelo teste, fiz o básico para passar pelo teste, vou rodar aqui no nosso teste, rodou de novo, e voilá, passou, então maravilha, nosso DTO entrado e saída está ok.

---

← [Criando o caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a10-criando-o-caso-de-uso-de-listagem-do-videos-com.md) · [Finalizando o caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a12-finalizando-o-caso-de-uso-de-listagem-do-videos.md) →
