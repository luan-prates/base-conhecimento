---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 14
titulo: "Teste de integração de casos de uso de deletar video"
duracao: "04:53"
status: transcrita
conteudo_id: 9053
video_id: "90614a39-15be-477d-9ebe-545d607a2832"
temas: []
---

# Teste de integração de casos de uso de deletar video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Mudar visibilidade do addids do builder de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a13-mudar-visibilidade-do-addids-do-builder-de-videos.md) · [Teste de integração de casos de uso de deletar video testar exception](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a15-teste-de-integracao-de-casos-de-uso-de-deletar.md) →

## Transcrição

**[00:00]** Continuando aqui a nossa saga de testes, testes de integração do nosso use case, de criação de vídeo, edição de vídeo, etc, das ações, das intenções da manutenção de vídeos. Então o que a gente vai fazer agora? É aumentar a cobertura de testes. Hoje nós temos aqui o testes, dentro de testes, feature, for, use case, vídeo, nós temos aqui o nosso create e o update, mas nós temos outros use cases, outras operações com use cases, então nós vamos trabalhar nelas. Vamos eleger um aqui para a gente trabalhar agora, estou dentro de vídeo, nós já testamos o update e nós testamos o create, vamos testar agora, por exemplo, o delete, vamos testar o delete.

**[00:46]** Bem simples, vou deixar o nosso use case que eu vou testar aqui e vamos criar o nosso teste de integração para ele. Então, CTRL J, clique no nosso terminal, posso criar um novo terminal aqui, PHP, Python, make, dois pontos, teste, os nossos testes a gente está deixando aqui só para ter a mesma linha, estou dentro de core, use case, vídeo, aí eu não subdividi dentro de outras partinhas, tranquilo, aqui dentro de vídeo nós vamos sempre para o nosso delete, vídeo, use case, não esqueça sobre o teste, o nosso use case delete foi criado com sucesso, perfeito, então eu vou colocar o vídeo para cá, e o que que a gente precisa para testar esse nosso use case?

**[01:52]** Ele é bem simples, simplesmente injeta o repositório, vamos ver a dinâmica dele aqui, vamos criar o nosso use case, eu pego no delete, vídeo, use case, já está fazendo aqui o bind, passa na interface, maravilha, delete, vídeo, use case, aqui a gente já faz um use case como metaseq, no metaseq a gente tem que passar um detour de entrada, passando o id, vai estar aqui o nosso detour de entrada, beleza, o id aqui eu não posso simplesmente passar um id fake, senão ele vai estourar um exception, aí eu poderia até testar, porque ele estoura um exception, ou seja, quem estoura na verdade a camada de infra lá embaixo, ela estoura um exception e sobe para cima, então eu poderia fazer aqui um expect exception, fazer um teste interessante, por enquanto eu vou fazer aqui com um id real, para testar com um id real eu preciso persistir algo no banco, então deixa eu persistir aqui um novo vídeo no banco, então vídeo recebe vídeo, pega o nosso model vídeo, pronto eu já persisti um vídeo no banco, e agora que eu passo um vídeo real, vídeo id, nós temos o response, você pode dar um debug nesse response só para ver se tem ele, vamos fazer aqui um dump, response, basicamente o response que a gente vai ter aqui no nosso detour de saída vai ter um deletet com o valor de true, e eu poderia fazer aqui ó, nem vou fazer o dump, bem simples, eu passo um div, passo o arquivo, pego o response e a propriedade deleta, só isso, esse teste aqui, opa, falhou, deixa eu montar um canal

**[03:40]** aqui que é mais fácil a gente ver os erros, esse aqui, vamos ver, tem um erro aqui, vídeo repositor interface não existe, porque aqui ó, eu não importei esse cara, ruim dessa parte de teste que ele não mostra quando eu não importei algo, então dá um erro que às vezes é algo simples que eu próprio vai escolher e mostrar, então deu certo, então com isso então a gente fez o nosso teste de delete também, nosso teste de integração foi use case delete, aí você poderia opcionalmente, embora eu não vejo necessidade, pelo menos não aqui, e fazer justamente ele, assert database has, assert database has, caso a gente puder fazer um missing, para verificar se está faltando ou não, exatamente como a gente fez no teste de integração, no teste de integração do repositório, precisa disso?

**[04:35]** Eu particularmente acho que não precisa, porque a gente já fez esse teste lá no próprio repositório, então se eu passei um dado correto para o repositório, ele já está ok, e lá a gente tem a cobertura de teste garante que ele realmente deletou, no caso fez a exclusão lógica. Então é isso aí, e está perfeito.

---

← [Mudar visibilidade do addids do builder de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a13-mudar-visibilidade-do-addids-do-builder-de-videos.md) · [Teste de integração de casos de uso de deletar video testar exception](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a15-teste-de-integracao-de-casos-de-uso-de-deletar.md) →
