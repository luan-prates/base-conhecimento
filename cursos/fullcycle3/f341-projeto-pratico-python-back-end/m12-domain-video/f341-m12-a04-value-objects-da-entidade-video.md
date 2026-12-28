---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Domain Video"
aula: 4
titulo: "Value Objects da entidade Video"
duracao: "05:42"
status: transcrita
conteudo_id: 12595
video_id: "0e7758f1-505a-40fa-b931-268593100486"
temas: []
---

# Value Objects da entidade Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Domain Video](f341-m12-domain-video.md)

← [Entidade Video](../m12-domain-video/f341-m12-a03-entidade-video.md) · [Criar video sem mídia](../m12-domain-video/f341-m12-a05-criar-video-sem-midia.md) →

## Transcrição

**[00:00]** Beleza pessoal, continuando aqui, a gente agora quer resolver esse to-do né, que é o que a gente precisava adicionar esses caras aqui. Então vamos lá, eu vou copiar eles daqui de cima só para ficar mais fácil de eu ver e não me perder aqui, tá bom? E vamos adicioná-los aqui agora, a gente vai ter o banner, que vai ser o nosso image media, tá bom? A gente vai ter um thumbnail, que vai ser o que? Vai ser também o image media. Então o image media, você já deve ter percebido que ele representa imagens, tá bom? E não vídeos. A gente tem, claro, o thumbnail ref, também vai ser uma image media. E por fim, temos o trailer, que vai ser áudio, vídeo, mídia. E o vídeo, que vai ser também um áudio, vídeo, mídia. E aqui na mídia é mídia, beleza? Então a gente agora pode finalmente apagar esses caras, mas uma coisa importante aqui é que todos esses atributos aqui, na verdade, eles são funcionais. Então eu vou dizer que ele pode ser isso ou nulo. Olha só, none, igual none. E por que eu estou fazendo isso? Isso aqui, na verdade, é mais uma vez o nosso domínio expressando as regras dele.

**[01:09]** Lembra que lá no começo a gente comentou que eu posso sim criar um vídeo que não tenha, por exemplo, nenhum atributo de mídia, nenhum arquivo de mídia nele? Ou seja, isso tem que estar expresso no meu domínio. Inclusive, quando você for criar imunitestes para a entidade aqui, eu recomendo que você tenha imunitestes que expressem isso também. Um imuniteste, por exemplo, eu consigo criar um vídeo apenas com esses atributos aqui de cima. Ou eu consigo criar um vídeo com todos os atributos também, inclusive esses atributos opcionais. Isso é interessante estar expresso nos seus testes. Mais uma vez, o design do nosso software, como a gente desenha ele, tem que seguir as nossas regras de negócio. E esse aqui, eu não lembro se eu já tinha usado esse barra, né? Isso aqui é a mesma coisa que o Optional, em volta do seu atributo, tá bom? Mas é só um jeito mais novo, que é utilizar esse pipe, na verdade não, é uma barra, dizendo que o meu banner pode ser um imageMedia ou nulo. E aqui eu só estou dando um valor default para ele de nulo, tá bem? Então, vamos importar o nosso imageMedia e vamos importar o nosso audioVideoMedia. Pronto, os dois foram importados aqui de cima, tá vendo? A gente pode finalmente resolver esse toDo. E o legal é que agora, a gente vai criar um método aqui, Update, que vai ser um método que recebe um monte de atributos, olha só. Inclusive o Copilot foi muito esperto aqui, tá? Porque eu quero realmente um método Update, bem genérico, digamos assim, mas você vai perceber que aqui ele está só tratando dos atributos simples, digamos assim. Então ele está atualizando o título, a descrição, o ano de lançamento, a duração, se foi utilizado ou não, e qual é o rating daquele vídeo, qual a classificação daquele vídeo. E aí depois a gente pode ter métodos como Def, Ad, Category, que recebe uma categoria, um id de uma categoria, e adiciona lá. Pode ter um Def, Ad,

**[02:56]** Genre. Def, Ad, qual que faltava? Cast Member, né? Isso. E é claro, se você quiser, você pode ter, ao invés disso, expressar isso como uma lista. Então Ad Categories, Ad Genres, Ad Cast Members, sem problema nenhum. Então eu faço isso só porque eu acho que vai ficar mais simples para o nosso caso, a gente não precisa ficar tratando cada atributo de uma maneira, porque para os nossos Use Cases em geral, a gente vai estar preocupado em ou atualizar o vídeo todo de uma vez, tá bom? Com tudo só, ou realmente adicionando algumas entidades relacionadas, e a gente também vai adicionar métodos individuais para cada um dos nossos Updates de imagens. Então a gente pode ter, por exemplo, Update Banner, a gente vai ter Update, vamos lá, vamos um por um, Thumbnail, Update Thumbnail Ref, e Update Trailer, e por fim, Update Vídeo. Por quê?

**[03:47]** Mais pra frente a gente vai ver que esses eventos, eventos não, desculpa, esses métodos, podem ser responsáveis por lançar eventos relevantes para o meu domínio. Então é importante que eles estejam, de certa forma, separados. Por exemplo, se alguém vier e atualizar um vídeo, adicionar um vídeo ao meu vídeo, minha entidade vídeo, eu posso querer que isso dispare algum evento de domínio que outras pessoas estejam escutando. Mais uma vez, mais pra frente isso vai ficar um pouco mais claro. Então assim, como você divide os seus métodos, isso vai realmente depender dos seus casos de uso, não tem uma regra específica para isso. Aqui no caso, a gente resolveu dividir o Update de atributos simples, digamos assim, em um só, tá bom? E depois a gente resolveu adicionar esses outros tipos aqui para cada atributo que eu posso atualizar. Então, por quê?

**[04:36]** Porque isso pode ser relevante para o meu domínio mais pra frente. E faltou só aqui, é claro, chamar o self.validate em cada um. Então vamos botar aqui o self.validate em cada um deles. E por enquanto a gente terminou aqui a implementação do nosso vídeo, tá com vários atributos. E deixa eu ver se ficou faltando alguma coisa. Não pessoal, é isso mesmo. Então acho que agora a gente está realmente finalizado aqui na parte de domínio. A gente vai voltar pra cá quando a gente falar de eventos mais pra frente. E de novo, isso aqui foi uma decisão minha de design, por um design mais simples. Mas mais pra frente a gente vê que, por exemplo, quando eu atualizo o Launch Year, eu quero que alguma coisa diferente aconteça, aí talvez faça sentido a gente ter um método mais específico, como atualizar Launch Year. Ou a gente poderia, por exemplo, ter um método aqui mais específico, um def publish, que ele sim iria trocar o publish para true. Mas mais uma vez, já estamos com bastante método e eu prefiro parar por aqui.

**[05:33]** E agora que o nosso domínio já está, de certa forma, completo, a gente está pronto pra começar a implementar os nossos use cases, mas isso vai ficar pra próxima aula.

---

← [Entidade Video](../m12-domain-video/f341-m12-a03-entidade-video.md) · [Criar video sem mídia](../m12-domain-video/f341-m12-a05-criar-video-sem-midia.md) →
