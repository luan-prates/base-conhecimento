---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 6
titulo: "Definindo os processos do caso de uso de criação de um vídeo"
duracao: "05:35"
status: transcrita
conteudo_id: 8467
video_id: "bdc448f6-4d5d-49a3-98a3-c6956483b69e"
temas: []
---

# Definindo os processos do caso de uso de criação de um vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [TDD e definir DTO de entrada e saída do usecase de criação](../m23-use-cases-video/f338-m23-a05-tdd-e-definir-dto-de-entrada-e-saida-do-usecase.md) · [Criando o método exec do caso de uso de criação de vídeo](../m23-use-cases-video/f338-m23-a07-criando-o-metodo-exec-do-caso-de-uso-de-criacao.md) →

## Transcrição

**[00:00]** O que que a gente vai fazer agora? Agora nós vamos trabalhar justamente no metaseq do nosso Creative User Case Mas antes disso é importante a gente entender os conceitos, ou seja, tudo aquilo que tem que ter de funcionalidade É importante também entender que eu vou fazer aqui de forma mais didática Então primeiramente a gente vai fazer da forma mais simples possível e depois a gente pode pensar mais em padrões, fazer um refletor Que por exemplo, a criação da nossa entidade Como eu vou fazer algo bem simples, não é mais pra gente entender a dinâmica Por enquanto eu vou simplesmente criar o objeto aqui através de um método, etc Mas depois a gente pode pensar a criação de, de trabalhar com os patterns Como por exemplo, criar um próprio Factor, um próprio Builder, enfim Primeira coisa, o que que vai acontecer aqui no nosso zx? Eu tenho que criar a nossa entidade, que a entidade vai ser persistida Então eu criei a entidade a partir do input Eu vou comentar aqui, create entity Usando este input, então a gente já cria essa entidade com este input que vamos ter aqui Próximo passo Bem, dentro do processo da criação da entidade Aí nós vamos adicionar as categorias Categories Ids Na entidade Vamos criar de categorias Ids Na entidade E, neste momento que a gente também tem que validar Lembra aquele validate que a gente fez lá no nosso, aqui ó Fabricando o nosso use case de general Onde a gente verifica se esses Ids que a gente recebeu Eles realmente existem no banco A gente vai fazer exatamente essa mesma lógica

**[01:40]** Só que essa lógica a gente vai fazer aqui, como nesse caso é mais complexa Tanto no momento que eu adiciono as, ou seja, as categorias No momento que eu adiciono os gêneros E no momento que eu adiciono os cast members Então eu tenho que fazer estes processos aqui Então veja que são bastante processos Depois disso Como eu disse, vale reforçar Não cria rate, porque eu vou fazer todos esses exemplos Ou seja, toda essa implementação neste use case Depois a gente pensa em outros partners Como criar um builder, vector e etc Enquanto, vamos entender a dinâmica Vamos fazer funcionar, porque é assim que funciona na vida real Você desenvolve, depois você vai lá, reflete E melhora teu código e é assim que a gente vai seguindo Então eu crio uma entidade Adiciono as categorias, os gêneros e os cast members na nossa entidade E aí eu poderia até deixar junto aqui, que é meio que junto Que a entidade faça mais isto daqui Próximo passo Eu vou utilizar o repositório Ou seja, o repositor, que é este cara daqui Repositório E vou persistir no banco Neste momento aqui, o importante de persistir É que eu vou persistir os dados da entidade E são dois processos Por quê?

**[03:01]** O vídeo, quando a gente vai armazenar este vídeo Eu não vou simplesmente pegar o vídeo e jogar ele lá no meu storage e etc Não, eu vou criar um path De acordo com o ID deste vídeo Então por isso que primeiramente eu vou persistir a entidade Com os dados básicos dela Por exemplo, quais são os dados básicos da entidade? Título, descrição Aquelas informações que são obrigatórias na entidade de vídeo Aí a partir deste momento eu vou ter o ID desse vídeo Ou seja, o ID dessa nossa entidade Aí neste momento aqui Eu persisti a entidade Aí eu vou fazer o storage do vídeo Usando o ID da entidade persistida Então é este o nosso fluxo E o próximo passo Então olha Entidade com os dados certinhos, validação certinha Tudo ok, tudo bonitinho Aí que eu vou persistir Próximo passo, eu vou armazenar Ou seja, vou usar o armazenamento do vídeo No caso da mídia Vamos chamar aqui de storage da mídia No caso é um vídeo A mídia do vídeo E dando tudo certo ou não Aí a gente tem que fazer o nosso processo de transept Aí neste ponto aqui também A partir deste upload Que é opcional No momento que eu cadastro um vídeo Não precisa necessariamente subir a mídia dele Você cadastrar o vídeo do vídeo Aí se eu cadastrar um vídeo E deixar armazenado assim Eu faço algo que é outro ponto Que é justamente Trabalhar com o nosso Event Manager Como que eu vou utilizar o nosso Event Manager?

**[04:42]** Para disparar o evento A partir do momento que eu cadastrei Uma nova mídia para o vídeo Vou disparar o evento, que vai ser justamente o evento Que depois vai comunicar com o RaptMQ, que pode ser o Kafka Pode ser qualquer outro serviço E neste momento ele vai pegar Estes dados deste vídeo que acabou de ser Feito o upload desta mídia Vai mandar para outro microserviço Que vai processar este cara e depois vai retornar para a gente Então veja que tem uma série de processos Este aqui é basicamente o que a gente vai fazer A partir de agora, então eu só queria mapear aqui O que a gente tem que fazer Quais são os nossos pré-requisitos E eu quero reforçar justamente esta ideia Então a gente vai criar algo de forma mais Manual, mais simples Simplesmente para entender toda a dinâmica aqui Depois a gente pensa um pouco mais Em outros padrões para não confundir Porque se a gente for metendo padrões aqui vai ficar bem Difícil também de explicar e para você entender também Então é isso aí e bora para a nossa próxima aula

---

← [TDD e definir DTO de entrada e saída do usecase de criação](../m23-use-cases-video/f338-m23-a05-tdd-e-definir-dto-de-entrada-e-saida-do-usecase.md) · [Criando o método exec do caso de uso de criação de vídeo](../m23-use-cases-video/f338-m23-a07-criando-o-metodo-exec-do-caso-de-uso-de-criacao.md) →
