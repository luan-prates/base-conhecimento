---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor api videos"
aula: 6
titulo: "Usar api adapter em todos os responses"
duracao: "05:48"
status: transcrita
conteudo_id: 9320
video_id: "31fa77e1-2b28-4057-9728-ea45def3fba3"
temas: []
---

# Usar api adapter em todos os responses

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor api videos](f338-m34-refactor-api-videos.md)

← [Criando um resource default de api](../m34-refactor-api-videos/f338-m34-a05-criando-um-resource-default-de-api.md) · [Padronizar as keys do default resource da api](../m34-refactor-api-videos/f338-m34-a07-padronizar-as-keys-do-default-resource-da-api.md) →

## Transcrição

**[00:00]** Continuando aqui o nosso processo de faturação, utilizando aqui o nosso mesmo API Adapter, o que que a gente pode fazer agora? Aqui no nosso show, a gente está utilizando aquele video resource. Minha ideia é a gente não utilizar mais nenhum resource específico para os nossos controllers, ou seja, para devolver o response e sim todos passar pelo nosso default resource. Eu posso deixar dessa forma aqui porque está ok, mas utilizando aqui o nosso default resource, não o nosso default resource, mas utilizando aqui o nosso Adapter, vai nos dar uma dinâmica mais interessante. Porque até mesmo se eu falar que quero chamar esse método aqui de true response, aí se um dia falaram, toda a nossa comunicação agora não é mais por JSON, e sim por XML, vai ser inviável acontecer isso, mas imagina que seja, aconteça esse tipo de necessidade. Então, eu poderia simplesmente deixar o nome do método bem genérico e aqui tanto faz o formato. Então eu mudaria o formato apenas aqui e todos os lugares, ou seja, tanto aqui quanto aqui, ou seja, todos os lugares que eu utilizasse o nosso Adapter, ele já teria recebido a resposta default. Então, feita essa constração, o que que a gente vai fazer agora? Eu vou criar aqui um método estático, a ideia é que todos os nossos response da API passem pelo nosso Adapter, eu vou criá-lo aqui embaixo, o nosso XML, public, ele vai ser estático para não ter que criar, no meu caso, não ter que criar o constructor da classe, porque se eu quiser passar isso, eu até poderia deixar assim, um default nulo, aí eu deixaria nulo, aí se eu chamasse o nosso JSON aquele valor de classe nulo, eu teria isso aqui. Se esse valor, não existir

**[01:40]** um valor para response, eu instalaria um exception, let's create a new exception, aqui que o response is null, até criar um erro específico para esse cara aqui, não tem necessidade, mas poderia. Então, isso aqui seria uma possibilidade, então vou dar um Ctrl Ctrl C aqui, só para ficar documentado, aqui eu vou deixar documentar também, e vou deixar exatamente como estava antes, então vou deixar no constructor isso aqui obrigatório e sem nenhum valor de default. Eu vou seguir a mesma linha, onde eu vou deixar esse método estático, para ficar mais fácil para a gente, e chamar ele aqui de JSON, ou parseJSON, ou o que você quiser, public static function JSON, e neste cara daqui, eu vou fazer o mesmo procedimento, utilizando o nosso people resource, na realidade aqui eu vou receber o objeto, porque aqui a gente tem um objeto, esse response do nosso use case, vou receber um objeto chamado de data, vou colocar aquilo de tipo objeto, vou chamar de objeto genérico, já que ele retorna um DTO, e aqui agora a gente faz um return new people resource, e aqui a gente passa o nosso objeto, exatamente como a gente fez lá, só que lá a gente

**[03:23]** está retornando um video resource, que a gente está retornando um default resource, e agora a gente tem um pequeno problema, que eu vou mostrar depois como resolver, é até difícil pegar esses probleminhas, então o que agora, eu não retorno mais esse video resource, agora eu pego o nosso API adapter, o nosso método estático JSON, pode até chamar de response, enfim, como eu já disse, e aqui eu passo isso, response, perfeito, e aí dá para fazer isso aqui para todos, agora eu vou rodar o teste, vamos ver o que vai acontecer, ctrl alt f, rodar todos os testes da API, olha, falha um, por conta desse error launched, porque não encontrou essa aqui, no nosso show, e é exatamente o ponto que eu quero mostrar, o que acontece, vamos olhar aqui o nosso teste do show, show, show, show, aqui ele pega os dados, e ele espera algo niste formado, o que acontece, ele retornou esse error launched, retornou, retornou certinho, mas ele retornou no padrão, esse padrão aqui, que é o meu case, é o error launched, então só para demonstrar aqui, eu vou ver no nosso próprio show, onde deu erro, vamos achar que é o nosso método show, aqui é o show, eu vou pegar esse response, e fazer um dump dele, só para mostrar, response launched, ctrl alt r para mostrar só esse código aqui, e veja que retorna error launched, ou seja, como a gente tem um resource default, eu preciso de alguma forma converter todas as keys do nosso resource, para o padrão correto, que no caso é o padrão que é o meu case, não

**[05:07]** é o padrão que é o meu case, mas todas as letras minúsculas, e cada elevação de nome, coloco um underscore, e o restante do nome, e assim por diante, então esse aqui retorna error underscore, que é o meu case, launched, e assim por diante, isso para todos, então esse aqui é o nosso create at, também saiu no formato errado, cast members, eu não quero isso, video file, trailer file, então veja, como a gente está utilizando um resource default, eu preciso mudar essa dinâmica, então para essa aula não ficar tão longa, eu vou pausar ela aqui, já está um pouco grande, e na próxima aula a gente vai trabalhar nosso default resource, onde nós vamos aplicar exatamente essa regra, onde a gente vai mudar justamente esse padrão, então é isso aí, e bora para a nossa próxima aula.

---

← [Criando um resource default de api](../m34-refactor-api-videos/f338-m34-a05-criando-um-resource-default-de-api.md) · [Padronizar as keys do default resource da api](../m34-refactor-api-videos/f338-m34-a07-padronizar-as-keys-do-default-resource-da-api.md) →
