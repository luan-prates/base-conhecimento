---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 5
titulo: "Testes e2e e implementar paginação"
duracao: "05:26"
status: transcrita
conteudo_id: 9063
video_id: "be9064df-4157-4783-bd75-7bc8b72acd4a"
temas: []
---

# Testes e2e e implementar paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Testes e2e e implementar controller de listagem de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a04-testes-e2e-e-implementar-controller-de-listagem.md) · [Laravel eager loading no repositório de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a06-laravel-eager-loading-no-repositorio-de-videos.md) →

## Transcrição

**[00:00]** Agora então, a gente fez o nosso teste de end-to-end para testar justamente a paginação. Vamos clicar aqui no novo teste, e pedir o teste coordination, conditions, então primeira coisa, eu bato o nosso endpoint, pego o nosso response, aqui eu vou testar o status code, para verificar se continua com o status code de ok, tentar, o que mais, quantidade de registros agora, vai depender da quantidade que eu inserir no banco, deixa eu inserir aqui uma quantidade, por exemplo, até agora já são vídeos, já está no nosso video factor, vou colocar aqui 20, perfeito, o nosso video, agora a gente tem 20, e eu vou esperar que o nosso response, seja 15, que é o valor de full, dentro de data, vamos ver se isso aqui vai dar certo, qf, ó, teve uma falha aqui, vamos ver porque, o status code é de 200, mas recebeu um 500, vamos ver porque o erro, teve um erro aqui de sdclass, fiz um resource, o que causa isso aqui ó, que o nosso videocomputador, esse resource, a gente não mudou aqui, deixa eu testar agora, vou retornar aqui o id, o video é name ou title, esqueço, já está pegando os outros que a gente já tem, não tem executive, vamos deixar aquilo que foi resolvido, depois a gente melhora, está ajudando aqui, mas,

**[01:47]** title, vou rodar de novo para ver se quebra ainda, melhorou, já está dando outro tipo de resposta, só está dando erro aqui na quantidade, a quantidade atual é 10, e aqui o esperado é 15, acho que a gente deixou o valor de full, para 10, precisa, o valor de full está 10, logo, precisa de data, total é 10, para o valor de full que a gente deixou lá, tranquilo, se tem influenciado aqui, olha aqui, o valor de full a gente deixou 10, aqui deixa para 15, tranquilo, agora o valor de full está 15, e eu posso testar a estrutura também, a estrutura vai ser de acordo com o nosso resource, então a gente tem que caprichar nesse cara daqui, isso que vai ser um chiquinho chato, queremos a description, deixa eu ver aqui, deixa eu ver o que a gente tem nos vídeos, vamos abrir aqui a nossa própria entidade de vídeo, a entidade mesmo, a entidade do domínio de vídeo, vamos para o vídeo aqui, que às vezes fica até difícil de ver, nós temos o WeAreLaunched, pegar o nosso DTO de retorno, fica mais fácil lidar com ele, esse cara aqui, o nosso UseCase, ele me retorna um DTO, vai lá nele, esse DTO aqui, estou lidando com esse cara, tem essas informações, esse aqui, resource, aqui só para a gente ter referência, nós temos os itens, deixa

**[03:34]** eu passar para cá, na realidade o Zita não adiantou nada ter feito isso, porque os itens são os próprios dados do banco em si, vou pegar lá a nossa tabela de vídeos, que vai trazer aqui para a gente, essas informações, WeAreLaunched, Opened, Reading, Station, Created, o Created é preciso? Não, mas vou mandar também, vou mandar para o Created, o Created está ótimo, beleza, e as outras informações de mídia, de repente o repositório está me mandando, estou curioso para saber o que ele está me retornando, vou pegar um bugzinho agora, só para a gente saber, se eu rodar vai passar provavelmente rápido, vamos testar de novo, vídeo, API test, vamos para o Alt F, está passando, mas eu vou dar aqui um dump nesse response, posso simplesmente usar um response dump, só para ver o que a gente precisa dump, e aqui o que ele está me retornando, o ID, o título, a Description, WeAreLaunched,

**[05:16]** Opened, Reading, Station e etc, vai me retornar essas informações.

---

← [Testes e2e e implementar controller de listagem de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a04-testes-e2e-e-implementar-controller-de-listagem.md) · [Laravel eager loading no repositório de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a06-laravel-eager-loading-no-repositorio-de-videos.md) →
