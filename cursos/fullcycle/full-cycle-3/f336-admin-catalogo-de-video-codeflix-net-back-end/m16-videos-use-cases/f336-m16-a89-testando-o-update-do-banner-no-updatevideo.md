---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 89
titulo: "Testando o update do banner no UpdateVideo"
duracao: "13:06"
status: parcial
conteudo_id: 10160
video_id: "491d60fc-6452-4180-b03d-a64db795a1b6"
temas: []
---

# Testando o update do banner no UpdateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando a remoção de relacionamentos](../m16-videos-use-cases/f336-m16-a88-implementando-a-remocao-de-relacionamentos.md) · [Implementando o Update do Banner](../m16-videos-use-cases/f336-m16-a90-implementando-o-update-do-banner.md) →

## Transcrição

> A legenda da plataforma termina em 09:17 de 13:06. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo ou muito bem-vinda a mais uma aula. Nesta aula a gente vai dar o seguimento ao teste do nosso update. E agora a gente vai entrar para a parte de mídias. A gente só fez aqui com os relacionamentos, um update com as informações normais ali. E agora a gente vai entrar para a parte de mídias. Na parte de mídias vai ser até parecido. Eu vou até pegar esse último teste que a gente fez. Esse vírus com relacionamentos. Cadê? Cadê? Update vírus categórico 10 vírus. É, eu vou pegar esse último teste que a gente fez que vai ser relativamente parecido com ele. Vamos lá. Lá para o final. Coloca esse cara. Ok. Vamos lá. Display Name, Update Vídeos.

**[00:46]** Update Vídeos. Update. Então a gente vai pegar ali a parte das imagens. Primeiro a gente pode começar. A parte dos arquivos na verdade. Mas primeiro a gente pode começar com o banner. Update Banner. Update Vídeos. Update Banner. Ok. Update Vídeos. Update Vídeos. Update Banner. A gente começa aqui com o banner. Update Vídeo. Update Banner. Beleza. Eu vou gerar um vídeo com todas as propriedades. E aí novamente a gente vai seguir algo bem parecido que é se eu não tenho o seu passo ele vai atualizar, vai criar ali né. Se eu já tenho um banner e se eu passo ele vai atualizar. E se eu passo nu e já tenho um banner ele vai manter o banner que já estava.

**[01:33]** Ok. Então o que eu faria aqui? Exemplo vídeo. Eu vou realmente gerar um vídeo com as propriedades né. Na verdade vamos lá. Update Vídeo. Update Banner. Vamos explorar primeiro quando eu não tinha o banner né. Insert Banner. Update Vídeo. Insert. Ah insert não seria o melhor né. Update Vídeo. With Banner. Plan. Vídeo. Have No Banner. Primeiro né, quando o vídeo não tiver banner ele vai atualizar e colocar um banner. Então Get Valid Vídeo sem as propriedades. Apenas isso. E aí a gente pode esquecer todas as outras partes aqui né. Category, Genre e etc. Isso é o que a gente não precisa por enquanto.

**[02:18]** Vou só passar aqui. O ID do vídeo né. Esse Input ele não está criando ainda com o banner nem com nada. Então a gente vai ter que passar aqui o banner no Input né. E ele pode ser Nullable. Então vamos lá. Vamos passar aqui o caminho do banner aí. Que na verdade o que a gente vai passar nem vai ser o caminho né. Vai ser igual a gente fez lá no Input. Vamos lá na verdade no Create. Create Vídeo. Se a gente pega o Input dele. Na verdade a gente pode ir lá. É aqui mesmo. Se a gente pega o Input. Esses carinhas na verdade são File Input né. Então vai ser a mesma coisa que a gente vai fazer ali. File Input Banner. Thumb. Thumb Health. Vamos primeiro focar no banner. E aí a gente fecha o banner. Depois a gente parte para os próximos.

**[03:03]** Então focar no banner aí. E vamos voltar lá. Update Vídeo Input. Na verdade é Update Vídeo. Opa. Update Vídeo teste né. Update Vídeo. Update Banner. Na verdade vai ser. Update Vídeo With Banner. When Vídeo Have No Banner. Ok. Então a gente vai adicionar em um banner né. Quando o vídeo não tem banner. Então o vídeo chegou sem banner. A gente faz o update. Ele adiciona o banner ali. Então vamos lá. A gente pegou o vídeo. Aqui a gente pode. Criar o Input. Aí nesse Input. A gente passa aqui. Banner. Dois pontos. Opa. Banner dois pontos. E a gente partilha aqui o fixture. Ponto GetValidBanner. GetValidImage. GetValidImageFileInput.

**[03:51]** Ok. Ele vai pegar ali um ImageFileInput né. Válido. Vai gerar ali uma imagem pra gente. Tá reclamando que o banner não existe ainda. Então a gente vem aqui. Novamente. Vai ter um carinha aqui. Que vai ser. Que vai ser então. O nosso. File. Input. Nullable. E vai ser o banner. Banner. Pode ser BannerFileInput. BannerFile. Tá melhor né. Que por depois vai ser Null. E a gente vai vir aqui no nosso UseCade. E vai passar esse cara. Vai passar esse cara aqui. Isso aí. Tudo bem então. Tá dando erro aqui. Porque realmente a gente não tem esse cara.

**[04:37]** Vamos voltar lá no nosso teste. CreateVideoTeste. Beleza. Passou o banner. Que ainda não. Na verdade. A gente mudou um pouquinho. Então agora é BannerFileInput. Beleza. Passamos ele. No VideoRepository. A gente vai trazer ali o ExampleVideo. Que é um cara que ainda não tem o nosso banner. Então a gente. Vai dar um Handle ali. Handle na verdade. Perdão né. Com Input. E ao final aqui. A gente pode esquecer. Todo esse lance aqui. De relacionamento. Porque a gente já testou. Exativamente ali pra cima. Todo esse lance aqui. De relacionamento também. A gente já não precisa mais. A VideoRepository. Beleza. Aqui também. A gente pode arrancar essa galera. Beleza. E agora. A gente foca no banner né. Então o que eu espero. Que aconteça com o banner. Como esse cara ainda não tinha. Né.

**[05:22]** Nenhum. Banner. Então ele vai. Criar pela primeira vez. Eu espero que chegue aqui. E o meu. Video. Banner. Né. Seja igual. E aí. Aqui. A gente vai acabar. Tendo que pegar. A gente não tem. Qual que é. O path do banner. Então. Eu vou vir aqui. Gerar um path pro banner. Input né. Var. Banner. Path. Vai ser igual. E aí. A gente só cria aqui um. FeatureString. Aqui. Passando aqui. O nosso. Né. Storage. Barra. E aí. A gente pode pegar do input. Aqui mesmo. Barra.

**[06:07]** Opa. Banner. Cadê. Banner. File. Input. Vamos voltar lá. É. Na verdade é que a gente não tem. Né. Mas vamos. Vai ser isso mesmo. Banner. File. Input. Vamos só ver aqui. No create. Video. A gente chamava. Somente banner. Então. Vamos chamar somente banner mesmo. Input. Banner. Ok. Então. Vem aqui. Controle. E aí. E nas banners. Vai. Ok. Então. Aqui vai ser o input. Banner. Belezinha. Repository. Né. Vai ser o id. E vai retornar o exemplo. Vídeo. Aí.

**[06:52]** Aqui no output. Eu espero que o banner. Output. Banner. File. URL. Should. B. E aí. A gente coloca aqui. File. Banner. File. Banner. Path. Na verdade. Banner. Path. Belezinha. B. Banner. Path. Ok. Aqui embaixo também. Eu espero que a hora que ele chame. De repository. Update. Ele passe aqui também o banner. Path. Banner. Path. Belezinha. E aí. Tem alguns pontos aqui. Que a gente precisa lembrar. Que ele tem que salvar o banner. Para salvar. Ele precisa usar o storage. Service. Então. É até mais um cara. No nosso. Aqui. Na nossa. Nas nossas propriedades.

**[07:37]** Aqui. Né. Nos nossos membros. Vou ter aqui um mock. Opa. Na verdade. Eu acho melhor pegar o mock lá embaixo. Mock. Storage. Service. E. Storage. Service. Que vai ser o nosso storage. Service. Storage. Service. Venho aqui. E. Coloco esse cara aqui. Opa. Eu arranquei. O Unity of Rules. Não. Unity of Rules está aqui ainda. Então. Ok. Além do Unity of Rules. Vai ser o storage. Service. E aí. A gente precisa. Né. Adicionar ele aqui. Criar ele. Né. Então. Storage. Service. E agora. New. Belezinha. Vamos voltar lá embaixo. No nosso teste. Que é o.

**[08:22]** Update. Vídeo. With banner. Aqui. Ok. Pegou. BannerPack. Tudo belezinha. Aqui também. A gente tem que atualizar o nosso storage. Storage. Service. Setup. E aí. A gente faz aqui. Opa. Na hora que a gente pegar o. Upload. O upload. A gente pode lembrar. Que ele recebe. Algumas carinhas. Né. Primeiro. Um filename. Depois um filestream. E por último. Né. Nosso conservation token. Então. Aqui. Each. E. String. Qualquer string aqui. Por enquanto é isso. Só pra encher. Já preenchei aqui. Aí. O segundo é um. É um. Stream. Né. Então. Each.

**[09:08]** E. String. MemoryStream. Memory. Opa. MemoryStream. E. String. MemoryStream.

---

← [Implementando a remoção de relacionamentos](../m16-videos-use-cases/f336-m16-a88-implementando-a-remocao-de-relacionamentos.md) · [Implementando o Update do Banner](../m16-videos-use-cases/f336-m16-a90-implementando-o-update-do-banner.md) →
