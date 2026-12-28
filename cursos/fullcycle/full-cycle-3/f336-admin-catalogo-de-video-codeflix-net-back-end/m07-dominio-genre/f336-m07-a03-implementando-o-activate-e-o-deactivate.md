---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Genre"
aula: 3
titulo: "Implementando o activate e o deactivate"
duracao: "08:30"
status: transcrita
conteudo_id: 8220
video_id: "9db43874-8653-405f-b269-f789714d16a5"
temas: []
---

# Implementando o activate e o deactivate

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Genre](f336-m07-dominio-genre.md)

← [Iniciando o agregado Genre](../m07-dominio-genre/f336-m07-a02-iniciando-o-agregado-genre.md) · [Implementando o update](../m07-dominio-genre/f336-m07-a04-implementando-o-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E, bom, nessa aula aqui a gente vai dar para o segmento, né, e a nossa criação da nossa entidade e raiz de agregação Gemma, né, o gênero. E bora lá! Aqui, né, a gente acabou criando já, mas aí tem alguns pequenos probleminhas aqui, né, tipo o nome HeartCoded aqui. Isso, bom, a gente pode gerar aí de maneira randômica, ficaria mais legal, né? Então, para a gente gerar de maneira randômica, a gente vai vir aqui na nossa fixture, né, e vamos criar aí um carinha, um public string getValidName, ok? Esse getValidName vai pegar do nosso faker, né, que a gente já tem aqui na nossa clássica base, faker, aí eu vou pegar uma categoria de comércio mesmo, categories, eu vou falar para gerar uma category e retornar essa uma que gerou.

**[00:53]** Beleza, vai retornar, vai criar uma categoria, o nome de uma categoria e vai retornar, e como a gente só tem a restrição de que não pode ser vazio, não vai ser vazio, aqui sempre vai retornar alguma coisa. Então, está tranquilo aqui o nosso getValidName. Beleza? E, bom, aqui também a gente pode criar um public Gemma, na verdade vai ser domainEnt, né, domainEnt.Gemma, que a gente, só apenas para gerar de exemplo, né, que a gente pode precisar aí de gerar de exemplo. Mas, por enquanto, a gente ainda não tem, então, não vou criar, porque por enquanto a gente ainda não tem, não precisa gerar exemplo. É, mas, na verdade, acho que a gente vai acabar precisando em breve, mas ok, por enquanto fica assim, né? Vamos lá, então, aqui. Agora que eu já tenho um getValidName, eu vou utilizar essa fixer, né, eu acabei nem puxando ela aqui. Vou fazer aqui, então, o nosso private readonly GemmaFixer mesmo, readonly GemmaFixer, GemmaFixer, e vai ser uma fixer.

**[02:01]** E aqui eu vou fazer um construtor, né, eu vou receber uma fixer, fixer, e vou passar para o nosso carinha, a nossa fixer, essa fixer que veio aí. Ok? Bom, belezinha, então. Só colocar aqui, né, que eu acabei Beleza, então, agora, ok, eu estou recebendo a fixer, e aí eu vou, esse name aqui vai ser, na verdade, a fixer, né, ponto getValidName. Ok. getValidName, lá embaixo também, getValidName. fixer.getValidName. Ok, então, nós estamos pegando aí nomes válidos, né, nomes randômicos também, para a gente fazer os testes.

**[02:52]** Vamos rodar os testes só para ver se está tudo certinho. No general, rodar todo mundo. E aí, ok, a gente parte para o update também, né, a gente vai ter o update, aí no update eu posso ter, estar gerando ali uma categoria, né, randômica, perdão, categoria, um gênero randômico, né, então eu posso estar gerando sim. Ah, ok. E também, outro carinha que eu posso ter é o nosso ativa e desativa, né. Vou trabalhar primeiro aqui com o nosso ativar e desativar, né, activate e deactivate. Eu vou criar um theory bem parecido com esse primeiro aqui, também, e vai ser, né, activate. E por que eu estou usando um theory onde eu tenho true e false? Porque eu quero, na hora que eu tiver uma categoria de novo, né, na hora que eu tiver um gênero já ativo e eu dou um activate, eu quero que ele continue ativo, né, e quando eu tiver um gênero que está desativado e eu dou um activate eu quero que ele vire ativo. Então, de qualquer forma aqui, né, eu vou testar o activate, aqui eu já sei que no final o meu resultado independente vai ser true, então eu posso dar um true be true. E aqui eu realmente vou criar ele conforme cada um desses carinhas, né, vai ser o nosso, o nosso, vai criar um que vai estar ativo e vai criar um que vai estar inativo, né, vai estar desabilitado.

**[04:25]** Ok? E aí aqui, na verdade, não só criar, né, eu vou criar ele, só que esse criar já vai fazer parte do arrange aqui e aí também eu já não quero ficar validando a hora sempre, né. A hora não sendo a hora default, pra mim eu já sei que deu certo. Lá no começo eu testei a hora, então já passou, já sei que está dando certo. Ok? Bom, então aqui eu vou criar um gênero, mas ele ainda, aqui ele vai ser parte do arrange, né, porque o meu act mesmo vai ser gênero, opa, gênero.activate e aí ele vai ativar o gênero e aí é pra ficar ativo, né, e aí é pra chegar aqui e ser true. Beleza? E o restante eu deixo aqui porque é pra verificar se os dados continuam certinhos, né. Mas enfim, activate, né, após o activate tem que ser true.

**[05:18]** Aí ele está dando erro, né, que ainda não existe o activate, vamos criar o activate. Então vem aqui no nosso teste, na verdade, vem aqui na nossa agregação e aí eu vou criar um activate aqui pra gente. Aqui, vai ser um public void activate, né. Esse activate, por enquanto, a única coisa que ele vai fazer vai ser o isActive igual a true. Ok? Na verdade, eu nem precisava quebrar, né, acho que aqui ele cabe. IsActive igual a true. Vamos ver se agora o nosso teste passa? Vamos rodar esse carinha aqui, né. Em ambos os casos tem que dar true, vamos ver.

**[06:04]** Deu true e deu true. Então belezinha, isActive, perdão, né, o activate rolando, né. Então vamos pro nosso próximo carinha que vai ser o deactivate. Vai ser exatamente igual. E aqui eu não pus muita descrição porque eu só tô dizendo que, poxa, o activate tem que funcionar, né, tem que dar certo. Ah tá, e aqui também, né, activate, que é o nome do nosso método. E aqui também, sentEatWithActive, também, né. Corrigi esses nomezinhos aqui que a gente acabou passando batido. Vamos lá então. Bom, aqui então é o nosso deactivate. Deactivate, né, desativar. Deactivate também, beleza.

**[06:59]** Então, bom, eu vou ter um true e vou ter um falso, vou ter um que já começa ativo e um que já começa inativo, e aí eu chamo deactivate. Deactivate. E quando eu chamo deactivate, né, independente aqui se é true ou falso, né, o que eu passei como se está ativou ou não inicialmente, ele tem que desativar. Então aqui should be false. Beleza. E bom, novamente, né, tá dando erro ainda, ainda nem está buildando, né, porque tá faltando aqui o deactivate. Vamos dar a criar o nosso deactivate também. Vai ser até bem parecido com esse carinha. Então vamos criar aqui. E aí vai ser o deactivate. Deactivate. Deactivate. E o deactivate vai ser esse true ou falso, que vai desativar de fato. Então vem aqui no nosso general test.

**[07:52]** E agora ele já está tudo ok. Eu venho aqui e vamos ver se está passando, né, o deactivate também está dando certo. Activate. Deactivate. Opa, perfeito, perfeito. Então nosso activate e deactivate também está funcionando, né, dois novos testes aí e implementação aí está ok. E por essa aula aqui vai ser isso aí. Nosso foco aí foi em alterar fixer e criar esse activate e deactivate. E na próxima, na nossa próxima aula, a gente vai partir para o update. Beleza? Bom, espero que vocês tenham gostado e até a próxima aula. Abração. Valeu!

---

← [Iniciando o agregado Genre](../m07-dominio-genre/f336-m07-a02-iniciando-o-agregado-genre.md) · [Implementando o update](../m07-dominio-genre/f336-m07-a04-implementando-o-update.md) →
