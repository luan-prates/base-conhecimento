---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 5
titulo: "Criando a interface do repositório do video"
duracao: "03:17"
status: transcrita
conteudo_id: 9763
video_id: "a094be78-8279-4f1c-923f-f67abdb15b9d"
temas: []
---

# Criando a interface do repositório do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Criando o Input e o Output do CreateVideo com records](../m16-videos-use-cases/f336-m16-a04-criando-o-input-e-o-output-do-createvideo-com.md) · [Criando o use case CreateVideo](../m16-videos-use-cases/f336-m16-a06-criando-o-use-case-createvideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. Bom, na última aula a gente iniciou, fez os DTOs aqui, né? Nesta aula eu havia falado que a gente ia fazer o User Case, porque a gente disse. Porém, vamos fazer primeiro o repositório, porque a gente vai precisar do repositório de vídeo, né? Conforme a gente fez lá no teste, eu vi aqui no teste. Aqui no teste, a gente colocou que tem um repositório de vídeo, então a gente precisa criar ele. E vídeo repository, né? A nossa interface. Aqui, o Input Opened, ele não encontrou. Vamos só confirmar que a gente criou esse Opened aqui no Input. Type a description in your language. Opa! Ficou errado. Opened, ok? Então agora aqui ele já vai encontrar. Ok.

**[00:45]** Bom, a gente vê que já alguns erros aqui já foram resolvidos, né? Então, vamos lá criar o nosso eVideoRepository. Vamos lá então no nosso domínio, porque é onde o domínio vai ficar. É o repositório, ele é intimamente conectado aí à nossa entidade. Então, na verdade o domínio aqui, né? Ok. Lá no nosso repositório. E aí a gente cria o nosso cara aqui. Add. Vamos colocar como Class por enquanto, né? eVideoRepository. Ok. Colocando ele aqui. Essas partes dele aqui. Vamos só pegar uma base aqui no nosso, por exemplo, no nosso GeneralRepository.

**[01:34]** Bom, a gente vai fazer exatamente igual a gente fez aqui no GeneralRepository, né? Pegar o Generic. O Searchable a gente não precisa, vamos colocar somente o Generic. Ok? Então vou pegar somente esse cara aqui. E colocar aqui nele. Ok. Na verdade vai ser vídeo, né? Belezinha. Saio esse cara aqui também, implementar a interface. Ah, na verdade, né? Eu acabei deixando aqui. Interface. E aqui a gente coloca esse cara como public. E ok. A gente vai ter o nosso GenericRepository do vídeo, né? O GenericRepository, se vocês lembram. A gente tem o Insert, que é o que vai inserir, que é o que a gente vai estar usando agora.

**[02:21]** A gente também já tem o Get, também já temos o Delete e o Update, né? A gente vai acabar implementando esses caras mesmo lá na implementação dos Adapters, né? Interface Adapters, na próxima camada. Mas por enquanto a gente vai usar esses caras no nosso Use Case. Então é bom a gente já ter ele. Ok? E bom, nessa aula aqui foi uma aula bem mais rápida aí, mas só pra gente já criar o nosso E-VideoRepository. Ok? Deixar ele já no jeito que a gente está usando. Ele está aqui nos repositórios, né? Então a gente vai acabar precisando dele ali no nosso Use Case. A gente vai ter algumas dependências, que vai ser o Repositório de Vídeo. Também o Unit of Work. E daqui a pouco a gente vai entrar para colocar também o nosso Storage Service, né? A gente pode chamar de Storage Service, que é o serviço que vai intermediar ali, fazer o...

**[03:06]** Interfacear o Storage Provider, né? Que no caso a gente vai usar o GCP. Beleza? Bom, muito obrigado por mais essa aula e até a próxima. Abração. Valeu!

---

← [Criando o Input e o Output do CreateVideo com records](../m16-videos-use-cases/f336-m16-a04-criando-o-input-e-o-output-do-createvideo-com.md) · [Criando o use case CreateVideo](../m16-videos-use-cases/f336-m16-a06-criando-o-use-case-createvideo.md) →
