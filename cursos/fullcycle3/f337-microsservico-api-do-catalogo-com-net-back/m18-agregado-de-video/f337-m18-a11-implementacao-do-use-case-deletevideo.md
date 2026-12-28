---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Vídeo"
aula: 11
titulo: "Implementação do use case DeleteVideo"
duracao: "02:55"
status: transcrita
conteudo_id: 12728
video_id: "f3a65e6b-5b46-4c98-9585-9e5f7717251a"
temas: []
---

# Implementação do use case DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Vídeo](f337-m18-agregado-de-video.md)

← [Testes unitários do use case DeleteVideo](../m18-agregado-de-video/f337-m18-a10-testes-unitarios-do-use-case-deletevideo.md) · [Testes unitários do use case SearchVideo](../m18-agregado-de-video/f337-m18-a12-testes-unitarios-do-use-case-searchvideo.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos a mais uma aula aqui do nosso curso, e agora que nós já temos o teste unitário para o Use Case Delete Vídeo, nós podemos implementá-lo. Então vamos lá, aqui no projeto de aplicação, nós teremos aqui um novo diretório na pasta vídeo, será o diretório Delete Vídeo, e aqui dentro nós teremos aqueles arquivos que nós sempre criamos para os nossos Use Cases. Primeiro nós teremos a nossa classe de input, então Delete Vídeo Input, nós teremos agora a nossa interface, então I Delete Vídeo, e nós teremos o nosso Use Case, que será o Use Case Delete Vídeo. Beleza, vamos aqui primeiro implementar o nosso Delete Vídeo Input, que precisa implementar um I Request, nós não precisamos especificar nenhum tipo genérico aqui, porque nós não teremos um output nesse Use Case.

**[00:47]** Então nós vamos definir aqui um Public Guide ID, onde nós teremos simplesmente o Get, porque esse campo será Read Only, nós vamos inicializá-lo no construtor. Então vamos criar aqui o construtor, recebendo esse ID, beleza, agora nós podemos trabalhar no nosso Use Case, esse Use Case ele precisa implementar I Request Handler de Delete Vídeo Input, e agora nós passamos de fato para o Use Case, que é a implementação desse I Delete Vídeo que nós criamos, vamos implementá-lo aqui, nós temos uma única dependência, que no nosso caso é o I Video Repository, vamos definir aqui, I Video Repository, com o nome de Vídeo Repository, e nós vamos inicializá-lo no construtor. E agora esse Handler, a única coisa que ele precisa fazer é chamar aqui o Vídeo Repository, o método Delete Async, passando o Request.id e encaminhando o Cancellation Toping, e é isso, nós já temos aqui o nosso Use Case implementado. Podemos colocar aqui um Async, vamos deixar um Async e um Await aqui, sem o Async e Await funcionaria da mesma forma, porque ele estaria retornando a task diretamente, e é o método que está chamando o Handler que deveria fazer o Await, né, dessa operação, assim como ele deve fazer quando nós colocamos o Async e o Await, tá, mas nós vamos colocar aqui para nós sempre lembrarmos aí de manter as boas práticas, métodos assíncronos, nós utilizarmos o Async e Await, beleza. Vamos agora executar os nossos testes, para nós verificarmos se tudo está funcionando, na verdade nós temos um único cenário, né, então vamos executar o nosso teste.

**[02:22]** Vídeo, Delete Vídeo, beleza, nós temos aqui algum erro, vamos importar, né, esse cara aqui, então basta nós referenciarmos o Use Case, beleza, e agora nós vamos executar os testes da classe RunAll, e vamos esperar aqui que os testes sejam executados, o teste seja executado, né, novamente temos um único cenário, e nós podemos observar que o teste foi executado com sucesso, portanto o nosso Use Case Delete Vídeo já está funcionando, já está disponível. Eu espero que você esteja gostando, nós nos vemos na nossa próxima aula.

---

← [Testes unitários do use case DeleteVideo](../m18-agregado-de-video/f337-m18-a10-testes-unitarios-do-use-case-deletevideo.md) · [Testes unitários do use case SearchVideo](../m18-agregado-de-video/f337-m18-a12-testes-unitarios-do-use-case-searchvideo.md) →
