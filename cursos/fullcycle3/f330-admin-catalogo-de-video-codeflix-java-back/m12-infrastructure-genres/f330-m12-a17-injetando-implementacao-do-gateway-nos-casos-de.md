---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 17
titulo: "Injetando implementação do gateway nos casos de uso"
duracao: "04:02"
status: transcrita
conteudo_id: 8804
video_id: "2c4278b8-b08d-4441-98af-894a0b599856"
temas: []
---

# Injetando implementação do gateway nos casos de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Implementando o método findall do gateway de genre](../m12-infrastructure-genres/f330-m12-a16-implementando-o-metodo-findall-do-gateway-de-genre.md) · [Início dos testes integrados do caso de uso de criação de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a01-inicio-dos-testes-integrados-do-caso-de-uso-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos bem-vindos a mais uma aula. E nessa aula a gente vai configurar os casos de uso, que até então eles são apenas classes, em bins do Spring, assim como fizemos para o Category, os casos de uso de categoria, e já vamos aproveitar e injetar o Gateway corretamente nesses nossos casos de uso de Genra. Então vamos lá, dentro de infrastructure.search.man.java, Configurations, aqui é onde a gente tem basicamente todas as configurações de Use Cases, então aqui a gente tem o Category UseCaseConfig, onde configuramos todos os casos de uso, e agora a gente vai criar a mesma coisa para o nosso gênero. Então vamos criar aqui o Genra UseCaseConfig, esse cara ele tem o arroba Configuration, ele precisa do GenraGateway, e a gente vai criar um construtor aqui, injetando o nosso Gateway, ele também Objects.requires nono, e a gente também vai precisar do Gateway de categoria, porque no nosso caso de uso de Create e Update, o Category Gateway é solicitado, então vamos também incluir aqui o nosso construtor. Legal, vamos pôr o final aqui, vamos aproveitar para quebrar já uma linha né, para ficar mais legível, aqui é Objects.requires nono, bacana.

**[01:33]** E aí beleza, agora a gente começa a expor todos os casos de uso, vamos abrir então aqui os nossos casos de uso só para a gente expor corretamente, Genra, Create, Retrieve tem o Get e tem o Find, beleza, vamos colapsar de novo aqui, vamos deixar eles aqui no cantinho para a gente só lembrar dos nomes aqui. Vamos começar então pelo primeiro, o Create, o cara em cima né, então Create Genra Use Case, ele é um Bean, e New Default Create Genra Use Case, ele precisa do Category Gateway e do Genra Gateway. Bacana, vamos ver se dá para ficar tudo numa linha só, dá para ficar tudo numa linha só, show de bola.

**[02:20]** Vamos fazer agora o do Delete né, vou até copiar aqui ó, Delete Genra Use Case, Default Delete Genra Use Case, ele só precisa do Category de Gênero. Agora é o Retrieve, então vamos copiar esse cara aqui, trazer para baixo, Get Genra By Age Use Case, Default Get Genra By Age Use Case, legal. Agora a gente vai fazer o List Genra Use Case, List Genra Use Case, Default List Genra Use Case, e por último o nosso querido Update, então Update Genra Use Case, Update Genra Use Case, Default Update Genra Use Case.

**[03:25]** Show de bola, então todos os casos de uso injetados aqui, a gente até pode tentar subir a nossa aplicação aqui, vamos executar ela para ver se não rola nenhum problema de Bean. E já está startado né, então já subiu em 6 segundos a nossa aplicação, tudo funcionando, deixamos nossos casos de uso pronto para serem injetados para os próximos modos onde a gente vai criar a API e vamos criar os testes totalmente integrados. É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método findall do gateway de genre](../m12-infrastructure-genres/f330-m12-a16-implementando-o-metodo-findall-do-gateway-de-genre.md) · [Início dos testes integrados do caso de uso de criação de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a01-inicio-dos-testes-integrados-do-caso-de-uso-de.md) →
