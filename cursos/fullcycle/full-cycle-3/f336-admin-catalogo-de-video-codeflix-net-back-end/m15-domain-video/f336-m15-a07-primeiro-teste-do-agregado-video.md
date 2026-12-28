---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 7
titulo: "Primeiro teste do agregado Video"
duracao: "05:40"
status: transcrita
conteudo_id: 9498
video_id: "06c65171-68f5-43ea-b73b-ace63562f02a"
temas: []
---

# Primeiro teste do agregado Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Setup dos testes do Agregado Video](../m15-domain-video/f336-m15-a06-setup-dos-testes-do-agregado-video.md) · [Primeiro teste do Video Validator](../m15-domain-video/f336-m15-a08-primeiro-teste-do-video-validator.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, bem-vindo a mais uma aula. E bom, na última aula a gente partiu ali, né, pra... A gente fez o setup e agora a gente vai partir aí pra de fato fazer o nosso primeiro teste, ok? Nosso primeiro teste vai ser simples, né? Apenas verificando ali se está instanciando ok a nossa entidade de vídeo, a nossa entidade, raiz de agregação de vídeo, então bora lá. var video igual, né, new. Aí a gente vai precisar daquele hélias, .domain, entity, .video, ok. Por enquanto aqui a gente, aqui está ok, mas vamos lá então criar esse hélias aqui. Beleza! using, for cycle, codeflip, category, .domain, .entity, e ok.

**[00:49]** Opa! .entity, entity, beleza. Aqui a gente vai chamar esse cara de .domain, entity. Vixe, fiz aqui bagunça, hein? .domain, entity, igual, ok. Então, vai ser uma .domain, entity, e aí a gente vai ter esse hélias .domain, entity, só pra, porque como o vídeo é o mesmo nome da namespace aqui, daria problema, por isso que a gente precisa desse hélias, né, conforme a gente já fez em outros agregados aí, outros testes, então ok. A gente agora já tem ele aqui, só que não existe o vídeo, mas tudo bem. E bora lembrar então do que a gente vai ter na nossa entidade de agregação vídeo. A gente teria o título, vamos lá, title, a gente também teria a nossa description, description, aí a gente também teria o open as, que é, se está aberto, se está aberto no sentido de que está lançado, se já foi lançado, está aberto ao público, então open as, a gente pode colocar true, também ter o published, né, se está publicado na nossa plataforma, também fica true, ok.

**[02:04]** Outro carinha que a gente vai ter também vai ser o ano de lançamento, né, então ano de lançamento, 2001, por exemplo, um vídeo de 2001, um filme de 2001, né. Outro carinha que a gente vai ter também vai ser a duração, né, então, poxa, vai ter 180 minutos esse filme, beleza, e acho que é isso, acho que a gente vai ter o created as também, mas o created as, ele vai ser preenchido automaticamente, né. Então, acho que é isso, título, descrição, open as, published as, ano de lançamento e a quantidade ali de minutos, né, que o vídeo terá. Bom, penso eu que é isso então, então bora lá, vamos fazer aqui as versões, então, vamos aqui, vídeo, ponto, should, na verdade não, é, o vídeo não precisa, né, vamos por aqui, vídeo, ponto, title, should be, e a gente põe aqui title, né, que é o que a gente passou, title, ok.

**[03:10]** Aqui, esse should, né, é o front assertions, ah, já está aqui, belezinha. Então aqui também a gente vai ter a description, vamos ver se o compiler vai ajudar, é, dessa vez ele não estava aqui não, vídeo, ponto, description, description, ponto, should, be description, ok, description, que é o que eu coloquei ali em cima, né. Então o próximo é o vídeo, ponto, Opened, ponto, should be true, que é o que eu coloquei, eu poderia usar o should be true direto aqui, mas eu vou usar assim porque daqui a pouco a gente vai deixar esse carinha um pouco mais dinâmico.

**[03:56]** Além do Opened tem o Published, né, Published, e aí a gente também tem o ano de lançamento, o ano de lançamento é o year launched, year launched, ok. E a gente vai ter também, né, o tamanho ali, né, do vídeo, né, o duration, ok. E o duration should be, opa, o ano de lançamento, né, tem que ser 2001, 2001, e o duration deveria ser a 180, né, que é o que a gente colocou ali em cima. Ok, até aqui, beleza, né, que ele realmente não vai encontrar porque não existe. E bom, por enquanto é isso que a gente tem que fazer, dar um new aqui, verificar se realmente as propriedades receberam os valores que a gente passou ali no construtor, e se recebeu é porque está tudo certo, aí o nosso primeiro teste está ok, a gente segue para os próximos.

**[04:54]** E claro, aqui ainda vai ter bastante outros campos, por exemplo, a gente também vai ter o rating, a gente vai ter a própria mídia do filme, a mídia do trailer, enfim, esse é um raiz de agregado bem completo, é um agregado bem grande, então vai ter entidades, vai ter OOP, vai ter NUM, então a gente vai de pouquinho em pouquinho, beleza? Nesse primeiro teste aí, a gente fez aqui o teste da estanciação ok, normalzinha ali, rápida, né, com as propriedades básicas, as propriedades que são mandatórias e que precisa ter, por enquanto a gente só vai trabalhar com elas, a gente vai implementar, depois a gente volta aqui e vai elaborando os testes mais, os outros testes, os mais elaborados, beleza? Bom, muito obrigado por estar comigo e até a próxima aula. Valeu, abraço.

---

← [Setup dos testes do Agregado Video](../m15-domain-video/f336-m15-a06-setup-dos-testes-do-agregado-video.md) · [Primeiro teste do Video Validator](../m15-domain-video/f336-m15-a08-primeiro-teste-do-video-validator.md) →
