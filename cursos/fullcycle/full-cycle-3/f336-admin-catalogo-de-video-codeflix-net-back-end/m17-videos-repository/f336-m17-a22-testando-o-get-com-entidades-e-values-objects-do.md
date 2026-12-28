---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 22
titulo: "Testando o Get com entidades e values objects do agregado"
duracao: "08:15"
status: transcrita
conteudo_id: 10359
video_id: "6d153211-6ddc-4b1d-aaca-ff75672fc1bb"
temas: []
---

# Testando o Get com entidades e values objects do agregado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando o throw de Exception ao não encontrar o video](../m17-videos-repository/f336-m17-a21-implementando-o-throw-de-exception-ao-nao.md) · [Implementando o get com os relacionamentos](../m17-videos-repository/f336-m17-a23-implementando-o-get-com-os-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula, então, a gente vai dar o prosseguimento e dessa vez a gente vai fazer, então, o nosso GET, né, com todas as propriedades, os sub-propriedades dele. Vamos pegar esse cara. Vou criar aqui embaixo, né, pra ficar juntinho com o outro. Aí o do throwException fica ali pra baixo. Então, GET WITH ALL PROPERTIES. GET WITH ALL PROPERTIES, GET WITH ALL PROPERTIES aqui também. Belezinha, então, a gente vai precisar, teve um update, que a gente fez update com ALL PROPERTIES, né. DELETE WITH ALL PROPERTIES. Ah, pode ser DELETE WITH ALL PROPERTIES também. Que a gente cadastrou todos aqueles caras, né, e aí depois a gente cadastrou os relacionamentos. Vamos ver se os relacionamentos já estão aqui.

**[00:46]** É, aqui a gente já cadastrou os relacionamentos, já cadastrou tudo, então vai ter um carinha exatamente como esse aqui. Vamos ver aqui pra baixo. Vamos ver aqui o nome. Beleza, mas vai ter bem mais coisas. Show. Então, a gente criou um videoExample, né. Pegou o ID já desse cara. Aí a gente foi lá. É, mas esse cara, como ele tá fora aqui, né, não precisava nem pegar o ID aqui. Ok. ExampleVideo, beleza. Criei ali os CachedMembers, criei as categorias, os genres. Fui lá. VideoCachedMembers, beleza. Adicionei já os relacionamentos. Aí, ok. Vim aqui, adicionei todos os caras e dei um SaveChangesAsync. Belezinha. É, na verdade eu precisava sim, né, dar o ID porque ele tá por fora.

**[01:34]** Perdão, acabei meio que voltando ali. Mas ok. E aí aqui, então, eu crio o nosso novo DBContext, né. Que vai ser o DBContext do agir ali, né, do act. Pegue o vídeo através desse ID. Vai ser esse cara aqui. Peguei o vídeo. E aí. Uma vez que eu peguei o vídeo, né, é hora de verificar se tá tudo batendo certinho, né. Aí, bom. A gente pode trazer novamente aqueles caras ali, né. Vou pegar toda essa galera aqui. A gente pode colocar essa galera aqui pra testar. Beleza. E a gente tem um Insert também, né. Não, mas o Insert a gente nem precisa.

**[02:19]** Vamos ver aqui. Vídeo.id.should. E aí tem que bater. Ah, é verdade, né. A gente vai precisar do exemplo vídeo porque a gente tem que verificar se o que ele trouxe são os dados certinhos, né. Então aqui tem o exemplo vídeo. A gente vai testar toda essa galera aqui que a gente já testou ali. Mas só pra confirmar. Mesmo no caso de ter relacionamentos. Vídeo.should.binu. Esse cara deveria estar lá em cima, né. Vídeo.should.binu. Ok. E aí dali a gente começa, né. Até que ele chega aqui. Vídeo.thumbhouse.should.notbinu. É, should not binu ok. Mas vídeo.thumb.should. Ah tá, should binu na verdade, né. Aqui seria should not binu.

**[03:05]** Should. Not binu. Should not binu. Beleza. Exclatumby também. Não precisa, né. Mas aí a thumb também não deve ser nu porque eu preenchi. Mesma coisa aqui pode ser dita para o nosso banner. Aqui também não precisa desse cara. E aí o banner. E também a mesma coisa para as nossas mídias. E a gente vem aqui. Mídia e trailer. Beleza. A gente pode remover thumb, banner, mídia e trailer. Ok, então a gente já tem aqui. Só que aí a gente precisa verificar se esses caras vieram certos, né.

**[03:50]** Vamos primeiro começar então com a nossa thumbhouse. Então, vídeo.thumbhouse.path.should.be. E aí a gente vai lá no nosso vídeo, né. éexamplevideo.thumbhouse.path. Esse cara tem que bater. Aí ele está reclamando. É só para eu colocar aqui e falar que não é nu. E aqui ele está reclamando. Também pode ser nu, mas eu já sei que eu atualizei lá em cima. Então não vai ser. Bom, além disso o próximo vai ser a thumb. Vamos ver aqui se o copilot vai ser espertinho. Não foi. Então a gente pega aqui e faz isso aqui com a thumb também. Thumb e aqui também thumb. Belezinha.

**[04:35]** E aí a gente faz exatamente a mesma coisa também para o nosso banner. Vem aqui. E coloca o banner. Banner. E aqui éexamplebanner. Beleza. Vamos rolar esse cara, né. Beleza. Vamos rolar esse cara, né. Ver se ele vai passar. Antes da gente ir para os próximos carinhas. Daí depois a gente vai para a mídia. E depois para os relacionamentos em si. Mas vamos já ver se esses carinhas que a gente tem aqui já vão conseguir passar bonitinho. E está lá passando, né. Então ele trouxe certinho o thumbhouse, o thumb e o banner. Ok? Então o próximo cara é a questão da mídia e também a questão do trailer, né.

**[05:23]** E esses caras aqui eles vão ter um pouquinho mais de coisas, né. Então a gente vai lá. vídeo.mídia. A gente já fez. Should not be null, né. Então eu posso já testar. Opa. Mídia. Eu posso testar, por exemplo, né. A mídia vai ter um encoded path. E esse cara tem que ser. Should be. Tem que ser igual ao nosso examplevideo. examplevideo.mídia. Nosso encoded path. Mas antes do encoded path a gente pode testar também. O nosso path, né. Que a gente tem só o file path, na verdade. File path. E eu venho aqui. File path também. mídia.

**[06:09]** E mídia. Ah. Opa. Beleza. Só que o. Ah. Na verdade aqui ele meio que zoou, né. É. Na verdade. Mídia. Na verdade fui eu que acabei zoando. Beleza. Não precisava dos dois, né. Somente um de abaço. E aí o status. O status também tem que bater com o status do nosso vídeo lá em cima. Então, mídia. status. Should be. examplevideo. status. O mesmo pode ser dito também para o nosso trailer, né. No fim o trailer vai ser exatamente igual aqui, ó. Vai ser esses três caras, né. Então aqui vídeo. trailer. mídia.

**[06:55]** Então, em vez de mídia trailer, né. Substituto o trailer. Mídia ali também. examplevideo. trailer. trailer também. Belezinha? Bom. Vamos rodar novamente. Vê se está tudo belezinha. Ok. Opa. Identifier accepted. Ah. Beleza. Eu deixei um ponto sobrando aqui, né. Que na verdade é só mídia file path mesmo. Trailer file path mesmo. Acabei zoando ali. Vamos lá novamente. Vídeo cute. Então lá. Get all properties rodando. Então todos esses carinhas vieram certinhos também, né. Então agora é hora de a gente verificar, né.

**[07:41]** As nossas... Os nossos relacionamentos, né. E aí que eu acho que talvez. Acaba que já não vai estar tão certinho como foi o outro. Mas, vamos lá. Ah. Bom. Então aqui a gente pode fazer, né. O vídeo. Na verdade. A parte dos relacionamentos, né. Acho que até ficaria um bom tema aí para a próxima aula, né. Já estamos em 8 minutos. Eu acho que essa parte agora vai demorar uns 10 minutinhos. Então na próxima aula a gente parte aí para fazer a parte dos relacionamentos também no Get. Belezinha? Obrigado por estar comigo mais uma aula e até a próxima. Valeu.

---

← [Implementando o throw de Exception ao não encontrar o video](../m17-videos-repository/f336-m17-a21-implementando-o-throw-de-exception-ao-nao.md) · [Implementando o get com os relacionamentos](../m17-videos-repository/f336-m17-a23-implementando-o-get-com-os-relacionamentos.md) →
