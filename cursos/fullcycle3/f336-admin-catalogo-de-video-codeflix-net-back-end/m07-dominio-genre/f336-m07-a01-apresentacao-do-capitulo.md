---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Genre"
aula: 1
titulo: "Apresentação do capítulo"
duracao: "06:02"
status: transcrita
conteudo_id: 8218
video_id: "f3ffc71a-e43d-41f2-a5ce-a2624ed9de59"
temas: []
---

# Apresentação do capítulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Genre](f336-m07-dominio-genre.md)

← [Recapitulando](../m06-api-interface-adapters/f336-m06-a41-recapitulando.md) · [Iniciando o agregado Genre](../m07-dominio-genre/f336-m07-a02-iniciando-o-agregado-genre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula aqui, a gente vai dar início ao nosso capítulo 6, que é o capítulo onde a gente vai tratar do domínio referente à nossa entidade de raiz de agregação em gênero, ok? Então, basicamente, a gente vai tratar ali do criar o gênero, criar a entidade de raiz de agregação do gênero, vai falar um pouco sobre ela e depois a gente vai partir para fazer as questões dos use cases, beleza? E bom, vamos lá então. Lembrando aí, olhando aqui na arquitetura, a gente vai voltar na questão do gênero, a gente vai voltar lá para as nossas entidades, a gente vai modelar a entidade aqui, que é onde fica as regras enterprise, as regras de negócio da companhia, onde ficam as entidades, os domínios services e assim por diante, beleza?

**[00:49]** Então, é ali a abstração mais que representa o negócio, digamos assim, que no nosso caso vai ser o gênero, beleza? Então, a gente volta lá para o nosso entity daqui e a gente parte para a nossa segunda raiz de agregação que é a entidade aí, beleza? Ou agregado, né? Então, vamos lá. Bom, aí está aí a genre, que vai ser o nome que a gente vai dar, e aqui, dando uma olhada geral, uma overview geral, categoria que a gente matou, agora a gente entra em genre, depois a gente vai para o cast member e depois um vídeo que vai ser muito massa de fazer. Todos aqui serão massas, mas no vídeo vai ter muita coisa e vai ser bem legal, né? Vai ter o evento que a gente vai disparar para o Revit, para encodar o vídeo, vai ter um monte de relação com todos os outros, né?

**[01:35]** E o gênero também já vai entrar em uma relação, vai ser bem legal a gente fazer. E aqui, novamente, depois que a gente fizer o nosso domínio aí, a nossa entidade, raiz de agregação, gênero, a gente vai partir para o use case dela e vai ser semelhante, os use cases serão create, list, delete, get e update, né? Porém, vai ter bastante particularidade aí, que é referente ao próprio gênero, vai ter bastante particularidades aí, conforme a gente for progredindo, vocês vão ver. E vamos lá, então. Aí, digamos que ali, a nossa situação hipotética, o nosso projeto aí, a galera de negócios nos falou o seguinte, né? Bom, gênero, né? É referente ao gênero ali, do nosso catálogo. O gênero, o que eu vou ter? Eu vou ter um nome, eu preciso ter um nome para identificar esse gênero, né? Claro. E, claro, a identificação dele por ID também, né?

**[02:22]** Por código, né? E etc. aí que a gente vai ter também. Aí o pessoal falou, cara, eu também quero habilitar e desabilitar um gênero quando eu quiser. Quando eu quiser eu habilito, quando eu não quiser mais que ele apareça, eu desabilito. Então, beleza? Outra propriedade aí, outras ações aí que os nossos operadores do sistema podem fazer, né? Habilitar e desabilitar um gênero, né? Também, a galera quer saber a data de criação daquele gênero. Então, beleza. Ok. E outra coisa também, o gênero vai ter categorias vinculadas, né? A gente vai poder ter o gênero. O gênero, na verdade, né? Eu acabei colocando o horror lá na nossa categoria. Mas, na verdade, o gênero que seria, né? O gênero do filme terror. Então, categoria, por exemplo, né?

**[03:07]** O gênero terror poderia ter categoria baseada em fatos reais. Uma categoria, por chamar-se assim, baseada em fatos reais, né? Talvez uma categoria lançamentos. E aí, se a gente for pensar, eu poderia também ter um outro gênero, o gênero ação, onde eu também poderia ter ações baseadas em fatos reais. Então, a gente vai ter categorias vinculadas a gênero. O gênero pode ter várias categorias. Porém, essas categorias, elas vão estar vinculadas a vários gêneros, né? A mesma categoria que é baseada em fatos reais pode estar vinculada a ação e vinculada também a terror, né? Então, a gente vai acabar tendo uma relação N para N, né? Uma categoria pode estar vinculada a N gêneros e o gênero pode ter N categorias. Então, vai ser uma relação N para N aí.

**[03:54]** Porém, não significa que ela... Ah, por ser uma relação N para N, pensando lá na nossa persistência, que ela vai ser N para N, não significa que na minha modelagem, no meu código, eu preciso transparecer isso. Porque categoria, eu não quero que categoria saiba que ela tem uma relação N para N com gênero. Categoria é só a categoria que a gente já criou ali, né? Aquela entidade categória ali, a entidade raiz da agregação que a gente fez, está perfeita daquele jeito. A gente não precisa transparecer a N para N lá nela, né? Então, eu posso deixar isso a cargo somente do meu gênero, né? Porque, por exemplo, em outro gênero, eu vinculo a mesma categoria. Então, pronto, a categoria vinculou em dois gêneros, né? Já é um N para N aí. Porém, no meu código, somente o gênero sabe dessa relação. E na modelagem, pode ser assim, né?

**[04:41]** Então, não tem problema ser assim. Na verdade, o ideal é que seja, né? Que a gente pondere bem aí o que compensa transparecer no código e o que não compensa. Não vai acontecer, não vai ter nenhum use case onde eu vou pegar a categoria e vou vincular ela ou vou procurar os gêneros relacionados a ela. Então, eu não preciso me preocupar naquela agregação em colocar algum tipo de relação com o gênero. Já o gênero, sim, né? O usuário ali na tela de gênero que ele vai vincular as categorias. Então, é ali que vai acontecer toda essa relação. Então, o gênero precisa saber dessa relação. Beleza? Então, ok, né? Eu vou ter categorias vinculadas aí no gênero também. E restrição ou regras que a gente vai ter, vai ser um pouco mais light do que foi no category, que a gente só vai ter uma restrição e regra, né?

**[05:26]** Que é, não pode ter nome em branco no gênero. Só isso. Ah, um caractere, cinquenta caracteres, trezentos caracteres, sem limite, pode mandar bala. Então, a gente só vai ter essa restrição. Não pode ter um gênero com nome em branco. Beleza? E é isso aí que a gente vai estar validando, né? E é isso, então. Isso aí já descreve totalmente o que a gente vai fazer nesse capítulo, né? Que esse capítulo a gente vai focar na parte de domínio desse cara. Aí no próximo capítulo a gente vai partir para os musiquéis. Beleza? Então, bora lá começar. Muito obrigado por estar comigo aí mais uma aula. Valeu mesmo e até a próxima, hein? Abraço.

---

← [Recapitulando](../m06-api-interface-adapters/f336-m06-a41-recapitulando.md) · [Iniciando o agregado Genre](../m07-dominio-genre/f336-m07-a02-iniciando-o-agregado-genre.md) →
