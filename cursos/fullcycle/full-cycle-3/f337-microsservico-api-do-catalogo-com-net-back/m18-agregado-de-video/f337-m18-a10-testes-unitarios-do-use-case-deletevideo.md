---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Vídeo"
aula: 10
titulo: "Testes unitários do use case DeleteVideo"
duracao: "03:53"
status: transcrita
conteudo_id: 12727
video_id: "c5b04f3d-6df4-46db-8e98-c34ea703963f"
temas: []
---

# Testes unitários do use case DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Vídeo](f337-m18-agregado-de-video.md)

← [Implementação do use case SaveVideo](../m18-agregado-de-video/f337-m18-a09-implementacao-do-use-case-savevideo.md) · [Implementação do use case DeleteVideo](../m18-agregado-de-video/f337-m18-a11-implementacao-do-use-case-deletevideo.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós começaremos a trabalhar com o use case mais simples de todos, que é o use case delete vídeo, onde nós recebemos um ID e no nosso use case nós encaminhamos esse ID para o repositório. É a única coisa que o use case faz, ele não tem nenhuma validação, nenhum passo adicionário, não precisa buscar nada lá no banco de dados, então é simplesmente essa passagem de informações para o repositório, que no caso é o ID, caso haja algum erro, qualquer exceção, a exceção será lançada para a camada superior. Então nós vamos primeiro criar os nossos testes, nós teremos um único cenário, já que novamente é um caso de teste muito simples. Aqui em application, dentro de vídeo, nós teremos um novo diretório que será o diretório delete vídeo, então vamos criar aqui delete vídeo, beleza, e aqui dentro nós teremos uma classe delete vídeo test. Nós vamos definir uma collection para esse caso de teste, para essa classe de testes, e nós vamos chamar aqui essa collection pelo nome da nossa própria feature, que é a feature video use case test feature. Não precisamos de uma feature específica para esse cenário. Nós vamos receber, portanto, essa feature aqui através do construtor, vamos defini-la aqui, vamos inicializar este campo no construtor, e aqui nós vamos começar a criar o nosso teste. Primeiro nós vamos colocar aqui a nossa factitrate, as definições do teste, beleza, vamos colocar aqui também a assinatura desse método, nós chamaremos de delete vídeo, que vai ser um método assíncrono. Bom, primeiro nós precisamos de um mock-to-repositório, então vamos obter aqui esse mock-to-repositório a partir da nossa feature get mock-to-repository,

**[01:43]** agora nós vamos instanciar o nosso use case, então nós teremos aqui use case, que vai ser igual a new, e nós vamos precisar de um alias, tá, então já vou colocar esse alias aqui, que vai ser use case, dessa forma, e nós vamos apontar para application.usecases.video.deletevideo, nós não temos ainda esse namespace, claro, porque não criamos ainda o nosso use case, mas nós vamos referenciar aqui use case.deletevideo, passando aqui o nosso repositório, beleza, em seguida nós vamos precisar, claro, de um input, então vamos criar esse input, que vai ser um delete video input, onde nós vamos passar um ID qualquer aqui, que no nosso caso será um new guide. Nós teremos agora a chamada de fato, né, o nosso use case, e nós vamos aqui, na verdade não temos nenhum retorno, nós não temos um output específico para esse use case, nós estamos retornando simplesmente uma task, então nós vamos dar um await na task, e vamos chamar aqui use case, handle, passando, claro, o nosso input, e um cancelation token .none Aqui você pode observar que nós nem mesmo configuramos o repositório, já que nós não estamos preocupados com o retorno do repositório, tá, basta nós verificarmos se o repositório foi chamado, o que vai retornar não nos interessa, pode ser o retorno default mesmo. E agora nós vamos fazer a verificação dessa chamada, então nós vamos aqui dar um await, repository, nós vamos colocar received1, o que quer dizer que o repositório recebeu uma chamada, e o método que foi chamado no caso deve ser o deleteAsync, que recebeu

**[03:29]** o input id, e podemos colocar aqui um arg n cancelation token, porque qualquer cancelation token aqui vai ser válido, tá, e beleza, dessa forma nós já temos o nosso cenário de teste, a única coisa que verificamos é, o deleteAsync foi chamado, se sim, é isso que nós esperamos, beleza, na próxima aula nós de fato iremos implementar esse use case, portanto vejo você lá.

---

← [Implementação do use case SaveVideo](../m18-agregado-de-video/f337-m18-a09-implementacao-do-use-case-savevideo.md) · [Implementação do use case DeleteVideo](../m18-agregado-de-video/f337-m18-a11-implementacao-do-use-case-deletevideo.md) →
