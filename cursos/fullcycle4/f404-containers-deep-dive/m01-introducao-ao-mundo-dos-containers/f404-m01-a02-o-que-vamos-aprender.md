---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Introdução ao mundo dos containers"
aula: 2
titulo: "O que vamos aprender"
duracao: "03:35"
status: transcrita
conteudo_id: 14559
video_id: "91a1ce00-9ec6-4e98-9ee6-4d2508b7cebc"
temas: []
---

# O que vamos aprender

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Introdução ao mundo dos containers](f404-m01-introducao-ao-mundo-dos-containers.md)

← [Introdução](../m01-introducao-ao-mundo-dos-containers/f404-m01-a01-introducao.md) · [Principais característica](../m01-introducao-ao-mundo-dos-containers/f404-m01-a03-principais-caracteristica.md) →

## Transcrição

**[00:00]** Bom pessoal, como eu falei no vídeo anterior, a nossa ideia aqui é que você consiga entender com um nível de profundidade muito bacana como é que funciona os containers, tá? E isso vai expandir muito a sua mente e vai te ajudar muito no dia a dia. Toda vez que você tem base, toda vez que você tem conhecimento mais aprofundado, ao invés de ficar apenas digitando um monte de comandinho que vai ficar fazendo a mesma coisa, aqui você vai ter base, legal? E para essa base nós vamos ter alguns pontos aqui para cumprir, para que você entenda. Agora saiba que eu vou passar slides explicando conceitos e em seguida, a cada ideia, a cada tópico, a gente vai colocar a mão na massa fazendo e construindo toda essa jornada aqui.

**[00:51]** Legal? Então, como que vai estar organizado aqui esse nosso curso, tá? Seguinte, a gente vai entender o que realmente são containers, nós vamos falar sobre namespaces e isolamento de recursos. Nós vamos falar sobre controle de recursos utilizando algo chamado de cgroups. Nós também vamos falar sobre a criação de um container de forma manual. Como que é possível a gente fazer isso? Legal? Também nós vamos falar sobre um cara que é extremamente relevante e que foi um dos precursores, inclusive, bem antes do Docker, que é chamado de LXC ou Linux Containers, tá bom? Também nós vamos falar sobre a OCI, a Open Container Initiative, que inclusive é uma das iniciativas que a própria Docker Inc.

**[01:46]** com outras empresas criaram para gerar esse mundo da padronização dos containers. Também nós vamos falar sobre dois caras super importantes, um é chamado de Containerd e outro é chamado de Runc, inclusive você vai perceber que o próprio Docker utiliza esses dois caras. Mas, como eu falei pra vocês, nesse curso a gente não vai ficar focando no Docker. A gente, inclusive, vai utilizar os componentes que o Docker utiliza, tá? Então vai ser bem interessante tudo que a gente vai aprender. Beleza? E por último, pessoal, e não menos importante, eu quero falar com vocês um pouco sobre os sistemas de arquivos que os containers utilizam para que eles sejam executados.

**[02:34]** Toda vez que você roda um novo container, você vai perceber que em diversos momentos, em tempo de execução, diversos tipos de pastas ali são montadas. E essas pastas trabalham com sistemas de arquivos diferentes para fazer toda a mágica rodar. Então a gente vai falar sobre sistemas de arquivos, como o tmpsfs, o proxy, a gente vai falar sobre o sysfs, o mq, o DebugFS, inclusive o Cgroups. Existe também, inclusive, só para te adiantar aqui, que alguns desses sistemas de arquivos são considerados pseudosistemas de arquivos, mas depois a gente segue nessa pegada, beleza? Então, essa é a agenda que a gente vai seguir.

**[03:22]** Bacana? Sem dúvidas, vai te ajudar demais a ter conhecimentos mais aprofundados sobre esse mundo. Então, vamos lá para a gente ir na nossa primeira aula sobre containers.

---

← [Introdução](../m01-introducao-ao-mundo-dos-containers/f404-m01-a01-introducao.md) · [Principais característica](../m01-introducao-ao-mundo-dos-containers/f404-m01-a03-principais-caracteristica.md) →
