---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Test data builder"
aula: 1
titulo: "O que são test data builders"
duracao: "06:06"
status: transcrita
conteudo_id: 11531
video_id: "2e8da9f7-7646-4e86-863c-d67373b120d9"
temas: []
---

# O que são test data builders

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Test data builder](f344-m06-categoria-test-data-builder.md)

← [Criando repositório buscável em memória para Categoria](../m05-categoria-repositorio/f344-m05-a11-criando-repositorio-buscavel-em-memoria-para.md) · [Criando test data builder para Categoria](../m06-categoria-test-data-builder/f344-m06-a02-criando-test-data-builder-para-categoria.md) →

## Transcrição

**[00:00]** Salve, nerds! Beleza? Continuando essa saga aqui do CodeFlix, nossa linha do catálogo, agora que nós já temos o nosso repositório em memória, eu não quero ainda ir para o SQLite, porque eu quero apontar um problema que a gente vai ter exatamente ali já nos testes em memória, não sei se você já percebeu, na verdade é um pouco do spoiler do que a gente vai ver aqui nesse capítulo, mas a gente começa a ter um pequeno problema em lidar com essas entidades, e a entidade vai ser algo que a gente vai sempre utilizar em todo tipo de teste, seja lá teste de end-to-end, de integração, nesses testes unitários toda hora a gente vai pegar uma entidade e querer criar uma instância para poder fazer alguma coisa. E o que que isso vai acarretar de problema? Vamos aqui para o nosso projeto, voltando lá para o que a gente fez aqui, aqui já no teste em memória do repositório em alguns momentos a gente utilizou o categoria create ou new aqui tanto faz para a gente não estar preocupado exatamente com regras de negócio, mas pegar uma entidade e filtrar ela, fazer um armazenamento, vamos pensar aqui também que eu possa ter um repositório que tem ali um banco de dados, a gente acabaria testando isso e se essa entidade é um pouco mais complexa aí você vai começar a espalhar criação dessa entidade, ter que ficar se preocupando

**[01:40]** em como você vai criar, quais parâmetros vão ser passados se você recebe muita coisa aqui no construtor ou também na operação de criar aí fica muito producente ficar fazendo isso em muitos testes a gente não tem a preocupação de que tem que gerar a entidade desse jeito, a gente só quer gerar uma entidade válida então essa repetição aqui ela vai dificultando os testes e muitas vezes também a gente quer uma entidade de uma certa forma e aí você tem que ficar usando vários métodos ou várias operações não somente o template para poder fazer isso então seria interessante que a gente tivesse uma forma para poder gerar essas entidades tirando essa preocupação dos testes e aí vai fazer com que também quando essas entidades mudem, elas vão mudar que o impacto nos testes seja mínimo e aí a gente vai trabalhar com um conceito chamado de test data builders esse padrão ele foi proposto pelo Steven Freeman que está nesse livro aqui de Object Oriented Software é um livro muito legal para você poder trabalhar com testes é um assunto que tem tudo a ver com o que a gente está vendo aqui no curso e na verdade não é um padrão nada inovador ele apenas vai ser o padrão design pattern builder aplicado nas entidades o design pattern builder é um padrão criacional aí vem

**[03:20]** a teoria de novo, vai puxar a orelha de você se você não sabe o que é isso vamos pegar aqui o caso se eu tivesse uma classe Category Builder vai ser uma classe totalmente desacoplada da minha entidade então a gente vai ter aqui métodos, por exemplo, eu quero passar um um nome aqui e eu poderia armazenar esse nome para a gente poder usar depois, posso usar também uma descrição para poder ser usado depois no final aqui a gente vai ter um método build e a gente vai acabar fazendo aqui isso aqui é um exemplo bem grosseiro do que seria o builder então na hora de fazer esse builder eu faço dessa forma aqui e isso me faz com que eu possa usar cada método que eu quiser os métodos não são obrigatórios e também essas variáveis posso ter um name aqui e uma descrição posso tanto ter valores padrões como ter valores aleatórios isso vai fazer com que as vezes eu não me importe com os dados se eu quero gerar a minha categoria então eu faço um category builder .build diretamente e ele vai criar para mim uma categoria com os dados padrões ou com os dados aleatórios então usar isso aqui diretamente nos testes livra com que o nosso repositório fique

**[05:00]** se preocupando ali necessariamente como usar as operações as vezes ele pode se preocupar tem um campo que é not null ai eu vou usar aqui o builder para poder passar essa informação mas se torna muito mais fácil e ai quando as vezes tiver um novo campo lá que for adicionado na categoria vamos supor que em algum teste eu só precisei do if description passando ele como null esse novo campo ele vai estar aqui com o valor default main e ai não vai impactar nos meus testes então a geração de entidades para testes que o meu objetivo é esse é um builder para testes das entidades faz total diferença para os nossos testes então o que a gente vai fazer é justamente criar um test data builder eu vou mostrar uma versão que eu uso nas minhas aplicações que vai ser muito flexível e a gente vai ter muita produtividade e flexibilidade também para poder trabalhar com essas entidades nos testes, então pessoal vamos começar a nossa saga, é isso ai e até a próxima

---

← [Criando repositório buscável em memória para Categoria](../m05-categoria-repositorio/f344-m05-a11-criando-repositorio-buscavel-em-memoria-para.md) · [Criando test data builder para Categoria](../m06-categoria-test-data-builder/f344-m06-a02-criando-test-data-builder-para-categoria.md) →
