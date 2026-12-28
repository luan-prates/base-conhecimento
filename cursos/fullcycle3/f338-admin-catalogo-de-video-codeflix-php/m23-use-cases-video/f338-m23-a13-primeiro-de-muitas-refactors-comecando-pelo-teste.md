---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 13
titulo: "Primeiro de muitas refactors começando pelo teste unitário"
duracao: "02:15"
status: transcrita
conteudo_id: 8542
video_id: "05809da5-7134-49c3-bb34-dad41cebfdb2"
temas: []
---

# Primeiro de muitas refactors começando pelo teste unitário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Validar ids no caso de uso](../m23-use-cases-video/f338-m23-a12-validar-ids-no-caso-de-uso.md) · [Proposta de refactor entidades e repositórios](../m23-use-cases-video/f338-m23-a14-proposta-de-refactor-entidades-e-repositorios.md) →

## Transcrição

**[00:00]** Começando aqui o primeiro passo da nossa refatoração, obviamente vai vir muitos passos, especialmente o nosso use case de criação de vídeo aqui, porque a gente tem que pensar que essa mesma lógica aqui a gente vai aplicar para outros use cases também, então a gente tem que pensar muito em questão de reaproveitamento, de refatoração, os princípios do SOLID e etc. Então, primeira coisa que eu vou fazer aqui é, você concorda comigo, a partir do momento que eu crio um new use case, que de certa forma a gente já estava lidando com todos esses dados, vocês já passaram toda essa interface, etc, então como eu estou repetindo esse cara aqui, aqui e aqui, isso daqui está uma prática terrível, terrível mesmo, logo esse construtor aqui ele é inútil, mas como eu posso em diferentes momentos criar aqui o nosso new use case, o que que é interessante, eu vou remover isso daqui, porque de certa forma a partir do momento que eu já fizer o new use case eu já vou estar validando o construtor dele, a assinatura do construtor, então que eu removo isso e aqui eu vou fazer um prefix, function, setUp, passo um parent, setUp, vou criar aqui uma propriedade, pode ser até privada, vou deixar ela protegida mesmo, sabe o nome do PHP de certa forma, e aqui eu vou chamar ela de useCase, eu poderia trabalhar com o PatternSymbol aqui, mas não faz sentido, ou seja, uma vez que eu inseri um valor nela, aí eu insiro de novo, mas sabe, então não faz, você cria um novo objeto de useCase, o que que eu vou fazer aqui, eu dou um ctrl x nesse cara, e aqui eu faço um vis, useCase, recebe um new use

**[01:44]** case, então aqui de certa forma eu já estou validando sim a assinatura do construtor, ou seja, quais são as interfaces que eu tenho já está lá, então já está ok, agora eu não tenho mais o nosso useCase, e hoje eu estou utilizando o useCase, faço simplesmente um vis, useCase, ok, fiz useCase, tudo certo, veja que isso aqui já está uma diferença gigantesca, vou dar agora um ctrl alt f para rodar todos os arquivos, e continuar passando tudo com sucesso, é exatamente o que a gente precisa.

---

← [Validar ids no caso de uso](../m23-use-cases-video/f338-m23-a12-validar-ids-no-caso-de-uso.md) · [Proposta de refactor entidades e repositórios](../m23-use-cases-video/f338-m23-a14-proposta-de-refactor-entidades-e-repositorios.md) →
