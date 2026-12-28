---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use Cases Refactor"
aula: 8
titulo: "Mover builder para a camada de domínio"
duracao: "03:12"
status: transcrita
conteudo_id: 8714
video_id: "9b63a6df-b3c4-45ac-a2f2-0ef7eb161874"
temas: []
---

# Mover builder para a camada de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use Cases Refactor](f338-m24-use-cases-refactor.md)

← [Criar videobaseusecase](../m24-use-cases-refactor/f338-m24-a07-criar-videobaseusecase.md) · [Criar builder de atualização de vídeo](../m24-use-cases-refactor/f338-m24-a09-criar-builder-de-atualizacao-de-video.md) →

## Transcrição

**[00:00]** Continuando, o que a gente vai fazer agora? Uma refatoração da refatoração, que é o seguinte Vou abrir aqui e mostrar o nosso Builder A gente deixou ele dentro do nosso Use Case de vídeo Mas, perceba o seguinte ponto, esse Builder por si só Ele não é específico da nossa camada de aplicação, que é o nosso Use Case Ele está ligado diretamente como você manipula o teu domínio Ou seja, como a gente vai manipular a nossa entidade logo, ele faz parte do nosso domínio Então, o que eu vou fazer aqui nesse processo de refatoração, é rastrar esse cara aqui para a nossa camada de Domain Aí eu vou precisar utilizar os Namespaces, como a gente está utilizando o VS Code e não uma IDE mesmo Como o PHPStorm, aí eu vou precisar renomear também os Namespaces, etc Aqui eu vou pegar esse Builder, vou abrir aqui a nossa camada de Domain Vou pegar aqui esse Builder Como esse Builder aqui é de vídeo, eu vou mostrar um diretório chamado Builder aqui também Por enquanto eu vou simplesmente mover, depois a gente muda o que tiver que mudar Então, eu vou rastrar o Domain Perfeito Então, eu trouxe meu Builder para cá Aqui o que eu preciso fazer, como eu posso ter vários Builders, ou seja, Builder de vídeos, etc E eu não separei meu domínio pelo recurso em si Eu poderia ter aqui dentro de Domain, vídeo, aí dentro de vídeo eu teria os Builders de vídeo Mas como a gente está jogando de uma forma diferente, o que importa é que na realidade não é como você estruturou Mas sim como você relaciona cada coisa Então, eu vou criar um diretório aqui dentro, de Builder, chamado vídeo Perfeito E pego esses dois Builders aqui e jogo para cá Pronto Movei, agora eu tenho que renomar o Namespace deles

**[01:41]** Não deixou eu mudar o Namespace deles, agora ele está dentro de App Então dentro de App, dentro de Core Domain Builder Vídeo Perfeito O mesmo para este, e para este daqui também Então a interface e a implementação Eu vou fazer um refactor nessa interface também daqui a pouco Mas por enquanto o cara simplesmente vai organizar onde vai ficar Beleza, então eu renomei aqui o Namespace, a rota opcional obviamente vai falhar Porque lá onde eu estou utilizando esse Builder, está com o Namespace errado Então, se eu olhar aqui dentro do nosso Use Case Vou utilizar ele aqui dentro também, deixa eu ver Aqui ó, o nosso Builder Vídeo está com o Namespace antigo Se eu tivesse colocado ele dentro da mesma, mas tinha que ter dado Vou pegar aqui o nosso Builder Vídeo Pronto Deixa eu ver se eu usei aqui no Create também o nosso Builder Não, só ali Então eu vou rodar os testes de novo Vou rodar aqui no API ActionTest, para rodar todos os testes E perfeito Então veja que a gente moveu o nosso Builder para a nossa gramada de Domain, faz mais sentido E o nosso projeto não quebrou, porque a gente já fez todas as correções necessárias Então é isso aí, e bora para a nossa próxima aula

---

← [Criar videobaseusecase](../m24-use-cases-refactor/f338-m24-a07-criar-videobaseusecase.md) · [Criar builder de atualização de vídeo](../m24-use-cases-refactor/f338-m24-a09-criar-builder-de-atualizacao-de-video.md) →
