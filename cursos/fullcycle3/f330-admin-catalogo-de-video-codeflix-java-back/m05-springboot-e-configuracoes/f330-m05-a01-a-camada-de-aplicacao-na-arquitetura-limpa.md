---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Springboot e Configurações"
aula: 1
titulo: "A camada de aplicação na arquitetura limpa"
duracao: "01:19"
status: transcrita
conteudo_id: 8407
video_id: "7802003e-9db7-4d86-ab9f-40b5e1974196"
temas: []
---

# A camada de aplicação na arquitetura limpa

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Springboot e Configurações](f330-m05-springboot-e-configuracoes.md)

← [Encerramento do módulo](../m04-usecases-categoria/f330-m04-a21-encerramento-do-modulo.md) · [Adicionando o springboot na camada de infrastructure](../m05-springboot-e-configuracoes/f330-m05-a02-adicionando-o-springboot-na-camada-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje eu vou introduzir o módulo de infraestrutura em vocês. Então, finalmente a gente chegou na camada de infraestrutura. A gente passou aqui pela camada de Domain, que a gente chama aqui no CleanArc de Entidades. A gente passou pela camada de Application, que são os casos de uso. E agora a gente entrou nas últimas duas camadas de fora, que são a do Controllers, Gateway e Presenters, que a gente chama de Interface Adapters. E a parte do Conexão com o Mundo Externo, que são Devices, DB, UI, Web, External, que são as partes dos Frameworks. Então, todos esses dois círculos de fora vão ficar centralizados no módulo de infraestrutura, que é o que a gente vai estar trabalhando agora. E é onde a gente vai configurar o Spring, o Flyway, onde a gente vai configurar a entrada de uma Request Web, conexão com o Mundo Externo, o MySQL da Evita, por exemplo.

**[01:01]** Onde a gente vai configurar a Injeção de Dependência para conectar esses Gateway, as implementações dos Gateway, aos casos de uso, a chamadas internas HTTP, onde a mágica vai acontecer de fato. E sou muito ansioso para começar, então bora pôr a mão na massa!

---

← [Encerramento do módulo](../m04-usecases-categoria/f330-m04-a21-encerramento-do-modulo.md) · [Adicionando o springboot na camada de infrastructure](../m05-springboot-e-configuracoes/f330-m05-a02-adicionando-o-springboot-na-camada-de.md) →
