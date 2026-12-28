---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 23
titulo: "Criando método que converte de Rating para string"
duracao: "04:58"
status: transcrita
conteudo_id: 9514
video_id: "70cc1774-efd2-48df-9269-451544aa3e1b"
temas: []
---

# Criando método que converte de Rating para string

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Criando método de conversão de string para Rating](../m15-domain-video/f336-m15-a22-criando-metodo-de-conversao-de-string-para-rating.md) · [Escrevendo o teste para o Value Object Image](../m15-domain-video/f336-m15-a24-escrevendo-o-teste-para-o-value-object-image.md) →

## Transcrição

**[00:00]** Olá pessoal, beleza? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai fazer a operação inversa. Na última aula, a gente fez o curation, que pega um string e transforma em rating. Agora, a gente vai fazer o rating para string, ok? Então, eu vou voltar lá no nosso teste, né? Aqui ele está falando que não está passando, mas na verdade está... Ah, é, só faltava dar o refresh aqui, né? Estava cacheado alguma coisa. Mas vamos lá, então. Vamos criar o inverso agora. Então, eu vou pegar esse mesmo carinha aqui. Vou vir aqui. E vou criar o rating to string. Rating to string, ok? Rating to string. E aqui eu vou inverter, então, esses carinhas aqui, né?

**[00:45]** Na verdade, esse cara aqui é esperado que vire o vr. Esse cara aqui... É esperado que vire o l, e assim por diante, né? Nosso 10 aqui é esperado que vire o 10. Nosso 12 é esperado que vire o 12. Nosso rate é esperado que vire o 14. Nosso data é 6. E o nosso 18. Beleza, né?

**[01:32]** Aqui eu vou inverter também. Então, vai ser o rating. Rating. E string, né? Expected string. Beleza. E aqui eu vou ter, então, o rating. E aí, esse rating vai ser true. String rating should be expected string. Ou true string sign, pode ser também. É true string, porque é um símbolo, né? True string sign, ok? Vamos dar um rating true string sign. Vamos dar o true string, só para não ter que sobrescrever o true string que ele tem.

**[02:19]** Então, vamos chamar de true string sign mesmo. Então, vamos lá. Salva esse cara aqui, ok? Bom, não vai nem compilar, né? Porque a gente ainda não tem esse cara. Então, a gente vai vir aqui no rating extensions. E vai fazer algo bem parecido, né? Vai ser um public static true string sign. Quem vai chamar vai ser o this, né? Rating rating. E aí, a gente vai fazer aqui também um switch. Switch, ok. Na verdade, a gente pega aqui o rating primeiro. Rating switch. Ele abre aqui o switch. Deixa eu só fechar aqui. E bom, aqui então, a gente pode já colocar, né?

**[03:05]** Rating pr vai para pr. Nosso rating. Ah, aqui na verdade eu não coloquei o que ele retorna, né? Ele retorna um string. Beleza. Agora ficou um pouco mais fácil. Vamos lá, o nosso rating l. Rating l vai retornar l. E assim por diante. Vamos lá. Nosso rating h10 vai retornar 10. Nosso rating 12. Rating 12 vai retornar 12. Aqui, né? Beleza.

**[03:52]** Então, bom. 12, 14, 16 e 18. Vamos voltar aqui, então. Rating 14, 16, 18. Beleza. Vamos ver, então, se nosso teste está passando. Se vai passar certinho. É isso aqui, né? Vamos passar todos aqui. E belezinha, passou. Bom, a nossa conversão, né? Esse rating vai string também está show. Vamos pegar aqui, então, todos esses testes de rodar só para ver se está tudo certo até aqui, né? Teve ali nos construtores, né?

**[04:37]** A gente adicionou rating. Bom, passou tudo. Então, belezinha. Tudo certo até aqui. Então, bom. Rating, a gente fecha aí a parte do rating, né? De adicionar o rating no vídeo. E nas próximas aulas a gente vai partir para adicionar os próximos, as outras propriedades, os outros values, as outras entidades que a gente precisa ali. Beleza? Bom, muito obrigado por estar comigo mais uma aula e até a próxima. Abração. Valeu.

---

← [Criando método de conversão de string para Rating](../m15-domain-video/f336-m15-a22-criando-metodo-de-conversao-de-string-para-rating.md) · [Escrevendo o teste para o Value Object Image](../m15-domain-video/f336-m15-a24-escrevendo-o-teste-para-o-value-object-image.md) →
