---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 18
titulo: "Teste de integração de casos de uso de paginar vídeos"
duracao: "05:26"
status: transcrita
conteudo_id: 9057
video_id: "5ff1ed88-48ce-423b-83b7-98f21f07010d"
temas: []
---

# Teste de integração de casos de uso de paginar vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Teste de integração de casos de uso de listar video testar exception](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a17-teste-de-integracao-de-casos-de-uso-de-listar.md) · [Teste de integração de casos de uso de paginar vídeos com provider](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a19-teste-de-integracao-de-casos-de-uso-de-paginar.md) →

## Transcrição

**[00:00]** Agora então a gente vai usar o nosso teste de integração no nosso use case de listagem dos vídeos, numa listagem paginada. Entra um ponto importante, eu preciso testar, por exemplo, até um nível de paginação quando eu passo, por exemplo, um filter, um order, um page, um total page, preciso? Sinceramente não, por quê? Porque a gente já tem um teste de integração que garante esse comportamento, por exemplo, quando eu passo um filter, quando eu passo um order, quando eu passo um page, um total page, a gente já tem tudo isso muito bem testado, então aqui eu posso simplesmente verificar qual é o comportamento em si, se tem algum exception, o que é que acontece, coisas desse tipo que a gente tem que se preocupar nesse nosso teste de integração, neste use case. Então vamos criar aqui o nosso teste de integração para ele, neste use case, ele está chamado aqui de paginate, então faz, eu criei aqui o nosso teste, vai estar para cima, vou aproveitar o último, vou mudar aqui o nome e deixar no suficiente o teste, teste videos, teste foi criado, teste de integração, nome especial corretinho aqui, e vamos passar aqui o nosso paginate, o paginate, o paginate, o paginate, o paginate, o paginate, o paginate, o paginate, então a primeira coisa que a gente faz é criar o nosso use case, use case, teste video use case, nela que eu vou injetar o nosso repositório, o repositório, use case, vou

**[01:50]** chamar o nosso metaseq, no metaseq eu vou passar o nosso gqo de entrada, onde eu passo o filter, o border, o page, o total per page, ou seja, informações obrigatórias para o nosso gqo de entrada, e agora simplesmente valida o nosso response, então vai aqui o nosso response, e o que que eu posso validar dele aqui, eu posso validar se me tornou algo, nesse caso aqui a gente não tem nada, então o total é zero, aí eu posso criar depois um provider para a gente testar vários cenários, por enquanto eu vou simplesmente criar algumas coisas, ou seja, alguns videos para a gente trabalhar, vou criar aqui alguns videos, vou criar aqui um count, e aqui 30 videos, e o total per page é 10, o log também vai na 10, embora a gente já tenha um teste para isso, mas eu posso permanecer nesse mesmo log, então aqui a gente criou 10 videos no banco, agora eu faço aqui um assert not null, não preciso, vou verificar diretamente o que que vai me retornando, então por exemplo eu faço aqui um xassert count, no count aqui ele retorna simple interface, isso ficou bem legal, vou pegar aqui o nosso response itens, caso itens a gente vai retornar no edit tool, o use case ali, no caso a camada de infra retorna a interface, então qual que é a quantidade, 10 que eu tenho que retornar, e a quantidade em si eu pego do nosso response, itens, mesmo,

**[03:36]** itens, perfeito, o que mais que eu posso verificar, posso verificar se o total, a quantidade que a gente tem aqui no banco, então o total é 30, assert equals, no count eu tenho que passar um inter equal, inter equal que é simplesmente um inteiro, então o equals aqui em cima também, lembrar disso para evitar erros, equals, então o total que a gente tem aqui é 30, quantidade que eu tenho no banco ali, e aqui no caso o response total, equals, mais, posso verificar se o current page é 1, last page, posso fazer a verificação de todas essas informações aqui, preciso, não porque como eu disse lá no nosso use case, no nosso teste de integração do repositório eu não fiz, mas eu colocar aqui quanto mais melhor, não tem problema, vamos rodar esse teste que vamos ver, aqui deu de erro, erro, a ordem precisa ser ASCII ou DESCII, perfeito, aqui no order a gente não passou a ordem, aí o próprio repositório gera esse exception para a gente, poderia ter deixado o enum, nesse caso o nosso título de entrada poderia ter deixado o enum, enum com ordem, interessante, aqui de novo, agora está dando outro erro aqui, o nosso teste para generation, é esperado o inteiro, mas retornou um array, ataca, espera que não é realmente um array, eu poderia ter deixado o count mesmo, dava certo,

**[05:16]** esse aqui realmente é para um array, cf, e passou, conto perfeito.

---

← [Teste de integração de casos de uso de listar video testar exception](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a17-teste-de-integracao-de-casos-de-uso-de-listar.md) · [Teste de integração de casos de uso de paginar vídeos com provider](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a19-teste-de-integracao-de-casos-de-uso-de-paginar.md) →
