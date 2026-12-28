---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Vídeo"
aula: 7
titulo: "Criação da fixture base para os use cases de Video"
duracao: "03:33"
status: transcrita
conteudo_id: 12724
video_id: "8a337342-ede7-41c2-aa34-28770509876b"
temas: []
---

# Criação da fixture base para os use cases de Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Vídeo](f337-m18-agregado-de-video.md)

← [Finalizando a camada de domínio](../m18-agregado-de-video/f337-m18-a06-finalizando-a-camada-de-dominio.md) · [Testes unitários do use case SaveVideo](../m18-agregado-de-video/f337-m18-a08-testes-unitarios-do-use-case-savevideo.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos a mais uma aula aqui do nosso curso, e nessa aula nós começaremos a trabalhar na camada de aplicação. Então, nós iremos desenvolver os use cases relacionados a entidades de vídeo. Mas, como sempre, nós começamos pelos testes. Então, nós iremos trabalhar aqui nos testes unitários, começando agora criando simplesmente a feature que nós utilizaremos como base para as demais features dos nossos use cases. Então, nós vamos até o projeto de testes unitários, até a aplicação. Aqui dentro de Application Use Cases, nós iremos adicionar outro diretório, o diretório Vídeo. E aqui nós teremos outros dois diretórios, por enquanto. Por enquanto, eu vou colocar aqui o diretório Common, e eu vou colocar aqui também o diretório Save Video.

**[00:46]** Nós iremos começar por esse use case. Aqui dentro de Common, nós teremos, assim como nós fizemos para as outras entidades, nós teremos aqui uma feature base. Então, nós teremos uma nova classe, que será a classe Vídeo Use Case Test Feature. Perfeito? E aqui dentro nós teremos uma implementação muito semelhante ao que nós tivemos para a parte de gênero. Onde nós obtemos aqui o mock do repositório, o mock do Admin Catalog Gateway. Nós criamos um gênero válido aleatório, e nós também obtemos uma lista de gêneros. Deixe-me verificar aqui onde nós estamos utilizando. Na verdade, nós não vamos precisar, eu imagino, utilizar essa lista aqui.

**[01:31]** Deixe-me verificar. Ah, sim, nós vamos utilizar para o search de Any Use Case. Então, nós já vamos implementar. Vamos manter aqui a feature de vídeo, com todos esses métodos que nós implementamos para Django. Então, deixe-me copiar todos esses métodos. Eu vou colar aqui, vou fazer aquela substituição que nós já conhecemos muito bem. Então, vamos substituir todas as consequências de Django por vídeo. Beleza. Vamos aqui criar os nossos alias. Temos aqui uma série de alias que precisam ser criadas. Na verdade, só o alias de Domain Entity. Eu pensei que nós teríamos aqui do Use Case também, mas nós não temos aqui neste arquivo. Então, vamos criar aqui este alias, apontando para a nossa namespace de Entity. E agora, vamos importar todos os usings que nós não temos aqui nesta classe.

**[02:20]** Vamos criar já a implementação para este GetVideoBeast. Então, nós vamos criar este método aqui. E nós faremos aquela implementação que também nós já estamos acostumados a fazer. Nós utilizaremos um Enumerable, um End, que começa em zero, que tem CountItems. E aqui nós teremos um Select, onde nós iremos criar o nosso vídeo e iremos transformar em lista. Dessa forma, nós teremos essa quantidade especificada aqui de vídeos sendo retornada. Beleza. Ao voltarmos aqui a nossa Feature, nós já não temos mais nenhum erro. Então, nossa Feature já está preparada. Qualquer Use Case que nós criarmos aqui e que não precisar de uma Feature específica, que tenha algum método específico, nós podemos referenciar diretamente esta Feature aqui, já que nós criamos esta Collection Definition para ela.

**[03:11]** Caso a gente precise de alguma especificidade para algum Use Case, basta nós criarmos uma outra Feature e herdarmos esta que nós acabamos de criar. Beleza. Dessa forma, nós iniciamos aqui o trabalho na camada de aplicação para os Use Cases relacionados à entidade de vídeo. Espero que você esteja gostando. Nós nos vemos na nossa próxima aula.

---

← [Finalizando a camada de domínio](../m18-agregado-de-video/f337-m18-a06-finalizando-a-camada-de-dominio.md) · [Testes unitários do use case SaveVideo](../m18-agregado-de-video/f337-m18-a08-testes-unitarios-do-use-case-savevideo.md) →
