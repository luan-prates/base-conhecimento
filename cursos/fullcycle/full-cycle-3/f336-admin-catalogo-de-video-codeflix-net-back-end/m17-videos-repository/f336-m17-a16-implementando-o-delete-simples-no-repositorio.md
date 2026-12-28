---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 16
titulo: "Implementando o Delete simples no repositório"
duracao: "06:09"
status: transcrita
conteudo_id: 10353
video_id: "254ce9db-a7f9-4486-b006-16553ae18462"
temas: []
---

# Implementando o Delete simples no repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando o Update com os relacionamentos](../m17-videos-repository/f336-m17-a15-implementando-o-update-com-os-relacionamentos.md) · [Iniciando a implementação do Delete no repositório](../m17-videos-repository/f336-m17-a17-iniciando-a-implementacao-do-delete-no-repositorio.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar prosseguimento, então, ao nosso repositório, né, ao desenvolvimento do nosso repositório. A gente fez o update já com os relacionamentos, então o update também tá ok. A gente vai lá aqui pra baixo, a gente vai ver que a gente tem alguns outros carinhas pra fazer também, né. O delete é um deles, né, o get também e o search. Então, vamos fazer aí o delete, né, no próximo passo aí a gente pega o delete pra fazer então. O delete, pensando aqui, né, antes da gente iniciar, a gente vai ter que deletar os relacionamentos primeiro, né. E, por fim, a gente deleta o item. E, em tese, é pra ele já cascatear essa direção pra as entidades que ele tem. Então, vamos seguir assim.

**[00:45]** Eu vou pegar aqui o nosso, vai seguir igual o update. E eu vou pegar o update, update with relations, eu vou pegar um update que tem até relacionamentos. Eu vou pegar até esse update with relations aqui. Update with relations, beleza. Esse cara aqui. E vai ter, na verdade, o delete, né. Delete. Ok, e aí a gente já vai criar um objeto com tudo que ele tem direito, né. A gente vai criar um objeto com... É, na verdade a gente pode fazer os dois, né. Fazer um simples mesmo, um que eu só crio e deleto e um que eu deleto com tudo. Então, primeiro a gente vai começar fazendo um simples, um que eu só deleto.

**[01:31]** Então, esse que eu só deleto, eu só vou precisar do ID dele, né. Esse cara aqui. Na verdade, nem do ID eu não precisaria pensar. É, sim, na verdade seria bom sim, eu precisaria do ID, sim. Então, vamos lá. Dei aqui o cache members, belezinha. Não preciso do cache members por hora, isso aqui eu só vou criar um cara mesmo, não preciso desses caras por hora. Vou criar um example video, vou pegar o ID dele. E os relations, não preciso desses caras por hora também. Já deu o save ali. Vou criar o dbcontext do act, né.

**[02:16]** Vou selecionar esse cara, save the video. E aí vou criar o repositório, não vou precisar fazer isso aqui por enquanto. Aqui no video repository eu vou dar um delete. Vai ser um delete. Aí vai ser o save the video mesmo. E aqui, assert dbcontext, né, eu vou pegar um assert dbcontext. E vou fazer o find, na verdade aqui eu posso fazer um first order full ou find também. O find vai acabar retornando nulo, né. dbvideo, ok. dbvideo should not be nulo. Na verdade aqui, dbvideo should be nulo. Opa, should be nulo.

**[03:03]** Porque eu quero que ele, né, venha nulo. Ah, não preciso, né, por enquanto vai ser só deletar esse cara, não preciso de mais nada aqui. E ver se ele vai deletar de fato. Então eu vou vir aqui, vou rodar esse cara. Vou pegar nosso teste aqui, vamos rodar essa galera toda. Beleza, rodando. Ok, quebrou, né, vamos ver lá onde que ele quebrou. Bom, foi no nosso teste, né, a gente nem implementou ainda, então não dava pra esperar muita coisa. Tá aqui falando, né, pô, recebeu a exception de nós, implementa de adfas. O que aconteceu, né, que a gente não nem implementou esse cara.

**[03:50]** Então vamos lá. Esse cara, ah não, esse cara quer ir no repositório lá. Então vamos vir aqui na EAF, repositório, nosso vídeo repositório. A gente tem um delete aqui que ainda não foi implementado, mas agora a gente vai implementar esse cara. Vou vir aqui. Vou usar um body. E boa. Então a gente já tem aqui o aggregate, né, o que a gente vai fazer, a gente vai pegar o nosso vídeos. Exclude, não, né, delete. Deixa eu só ver aqui se é esse mesmo.

**[04:39]** É, vídeos, né. E aí a gente tem um remove, né. Remove. E aí a gente passa o nosso aggregate. E aí a gente dá um return test completed. E boa. Ah, por hora, acho que é isso que a gente precisa, né. Ah, remove, retorna, ele vai dar um save changes lá por fora. Lá no nosso teste, né. Ah, vamos voltar lá no nosso teste. Ele vai dar um save changes aqui por fora. E em tese é pra não encontrar mais.

**[05:26]** Vamos rodar esse cara pra ver se é esse mesmo. Run. E boa, de fato, né. Foi ali, rodou e realmente, não, não, né, deletou, não tinha mais aquele item ali. Então perfeito, é isso que a gente precisava por hora, né. Nesse cenário simples era isso, né. Na próxima aula a gente vai fazer um cenário mais complexo. Esse cara vai ter, vai ter as mídias, vai ter os value rules, também vai ter os relacionamentos. E aí a gente vai deletar e tem que deletar tudo. Então na próxima aula a gente parte pra fazer o delete mais complexo, belezinha. Obrigado por estar comigo mais uma aula e até a próxima. Falou.

---

← [Implementando o Update com os relacionamentos](../m17-videos-repository/f336-m17-a15-implementando-o-update-com-os-relacionamentos.md) · [Iniciando a implementação do Delete no repositório](../m17-videos-repository/f336-m17-a17-iniciando-a-implementacao-do-delete-no-repositorio.md) →
