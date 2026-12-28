---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 13
titulo: "Usar o objeto de valor média na entidade de vídeo"
duracao: "05:10"
status: transcrita
conteudo_id: 8213
video_id: "be25abd8-ec4a-47c6-947f-97757da66067"
temas: []
---

# Usar o objeto de valor média na entidade de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Criar objeto de valor de média](../m20-entidade-video/f338-m20-a12-criar-objeto-de-valor-de-media.md) · [Objeto de valor para trabalhar com a média do vídeo](../m20-entidade-video/f338-m20-a14-objeto-de-valor-para-trabalhar-com-a-media-do.md) →

## Transcrição

**[00:00]** já criamos aqui o nosso objeto de valor de mídia, pelo menos a base do que a gente precisa para esse objeto de valor e agora vamos definir nosso atributo na nossa entidade vídeo para receber justamente este cara a gente já começou a fazer aqui ó, vou ter aqui um trailer file que vai receber justamente esse objeto de valor, logo eu já estou deixando bem claro que este trailer file tem que ser do tipo mídia, perfeito, vamos ver aqui ó, vamos fazer o teste agora obviamente vai falhar, agora vamos fazer a nossa etapa green e depois o nosso refactor posso duplicar aqui ó, só que esse cara vai ser um tipo mídia, o nome mesmo, vou fazer exatamente o mesmo teste chamado trailer file, o valor de pool de novo, de forma que eu não obrigo a colocar alguém meida, né, mídia corta o nosso mídia, ok, modo teste novo e beleza e agora o que a gente faz, se eu tento acessar aqui ó, eu consegui, se eu tento acessar esse cara eu vou conseguir porque eu acertei ele, mas a gente entrou no mesmo ponto que a gente teve no nosso image por exemplo, quando o passo está nu, ele vai dar um erro, então se eu tentar acessar edit trailer file e o valor estiver nu, ele vai dar um erro, então eu posso fazer isso aqui ó

**[01:41]** para evitar o erro, agora vou retornar, não, não o file, retornar o nosso trailer file e retornar um tipo mídia, lembrando que está opcional eu posso criar uma entidade de vídeo sem definir a mídia, depois eu posso lá e subir a mídia, sem problema beleza, e eu posso recuperar esse teste aqui que a gente fez, bem mais ou menos o que a gente precisa o nosso primeiro teste, vou verificar se não está nu, porque não tem retornado o valor de full, de trailer file que é o método que a gente fez lá, e eu vou verificar se ele realmente é uma instância de mídia se agora não fosse uma instância de mídia, ia dar um erro já aqui no momento que a gente criou o construtor vou dar aqui, retapa ret, maravilha, e agora então vou recuperar a mídia, mas em que que eu quero recuperar?

**[02:47]** como eu tenho a mídia, defini todas as minhas propriedades como protegidas, se eu tenho que acessar algo da mídia por exemplo, eu quero acessar aqui o status, quero acessar o file path, logo se eu faço aqui, para recuperar a mídia eu tenho a mídia aqui, mídia recebe entity, que é a nossa entidade ali, e aqui eu pegaria o nosso trailer file beleza, então tem aqui a nossa mídia, se eu tentar fazer mídia, getfilepath, vai dar erro, isso aqui dá um erro, por que? vou até rodar aqui, está dando erro, veja que justamente porque esse cara, esse atributo ele é protegido, tem que ser mesmo porque se eu deixo público, evitaria caso eu queira validar alguma coisa do tipo, então, o que a gente pode fazer?

**[03:37]** sabe aquela linha secret, aquela métrica de linha secret? eu posso copiar essa mesma loja aqui para lá, para não ter que utilizar secret lá já que secret está ligado diretamente com a entidade, eu trago secret para cá, aí eu nem preciso gerar essa exception, posso deixar ele gerar a própria exception se ele quiser ele já vai gerar exception caso não encontre, eu vou deixar ele gerar exception mesmo, isso, então criei basicamente o nosso método mágico get e simplesmente retornei a propriedade que eu estava tentando pegar, se não existir, ele vai estourar uma exception, tem que estourar mesmo rodar aqui de novo, maravilha, você pode ativar o wiredamp aqui, vai ver que ele realmente está recuperando este valor a gente pode ativar um teste também se quiser, pega aqui a mídia, pode pegar a mídia, file path, posso ir direto aqui eu faço um assertEquals, aqui eu faço um this, assertEquals, daqui a pouco faço o que é esperado e aqui o que a gente tem o que é esperado? é esperado que retorna path video mp4, é isso, então roda aqui, passou, é exatamente isso que a gente precisa aí para verificar a água de consenso, o que a gente faz? roda todos os testes de arquivos, para verificar lugares que eu não passei no nosso trailer file se está dando algum erro, roda todos os testes de arquivos e continua passando tudo normal, é exatamente isso que a gente precisa

---

← [Criar objeto de valor de média](../m20-entidade-video/f338-m20-a12-criar-objeto-de-valor-de-media.md) · [Objeto de valor para trabalhar com a média do vídeo](../m20-entidade-video/f338-m20-a14-objeto-de-valor-para-trabalhar-com-a-media-do.md) →
