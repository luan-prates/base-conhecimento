---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para DevOps"
modulo: "Módulo 08"
aula: 2
titulo: "EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-2)"
formato: video
duracao: "06:21"
status: transcrita
video_id: "6a2858d288bbf5b63768eead"
temas: []
---

# EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-2)

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para DevOps](../d06-ferramentas-de-ia-para-devops.md) › [Módulo 08](d06-m08.md)

← [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-1)](../m08/d06-m08-a01-eficiencia-extrema-no-ciclo-de-entrega-pt-1.md) · [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-3)](../m08/d06-m08-a03-eficiencia-extrema-no-ciclo-de-entrega-pt-3.md) →

## Transcrição

**[00:07]** Então vamos dar 1 olhada aqui no meu módulo 8 de CICD beleza? Eu estou de novo pegando 1 arquivo, ele vai criar 1 tarefa que eu também ao invés de eu criar na pasta de tools eu tô criando aqui dentro mesmo então dá para perceber que eu posso fazer 1 arquivo inteiro ou então eu posso separar bonitinho pastas etcétera fica aí a modo do freguês né então criei 1 ferramenta ali que é 1 analisador de ele vai ler 1 arquivo retornar o conteúdo para análise dos gargalos né então de novo eu tô tentando reduzir o meu o meu tempo de deployments, trabalhando com questão de cache, aonde eu posso reduzir ali o tempo e tornar a minha pipeline de GitHub actions mais performática. Eu vou pegar ali dentro do repositório vou pegar esse wokflow lento e eu já vou mostrar para vocês o que que é esse wokflow. E aí eu estou pegando 1 agente que é o agente CICD, eu vou só mostrar para vocês rapidinho quem é esse caro.

**[01:07]** Esse agente, ele vai ser 1 engenheiro de plataforma em CICD, o objetivo dele vai ser otimizar pipeline de entrega, reduzir tempo de e garantir que os sejam seguros. Além disso ele vai ser, qual que é o dele? 1 especialista em que odeia, muito forte, desperdício de tempo de ele domina estratégias de, builds e cannery deployment. Só para vocês entenderem o que é multistege. Multistege é 1 técnica do docker em que, por exemplo, eu tenho ali 1 imagem em Gol, gigantesca, porque para gerar aquela imagem eu preciso bildar ali a biblioteca, bildar os artefatos etc geralmente quando a gente está bildando 1 imagem em gol, eu vou até ver se eu consigo mostrar 1 exemplo aqui, né? Então da própria documentação oficial, então aqui, multistaging Build. O que que é 1 multistaging Build? O que que ele está fazendo aqui, né? Aqui ele está rodando 1 cara, né?

**[02:18]** Que que ele está fazendo? Ele está pegando, ele está fazendo 2 né? 1º ele está fazendo porque às vezes o que acontece? Às vezes eu preciso rodar 1 imagem que ela vai ficar gigantesca e essa não é a boa prática do docker né 1 das boas práticas do docker para quem conhece 1 pouco mais sobre contêiner é que o docker eles têm que ter 1 única responsabilidade né que vem até 1 pouco do solid né o Single Responsability né que é o S né o do solid. Além disso ele tem que existir como 1 serviço até porque ele roda como 1 serviço ele roda em background na nossa máquina esse contêiner, ele tem que ter 1 única responsabilidade, ele tem que ser sem serviço e ele tem que ser o menor possível. Até porque como ele é 1 contêiner e ele quer sair daquela ideia de máquina virtual que já é gigante e cheia de giga e etcétera né, ele quer ter o máximo de abstração possível né, só para ter o mínimo necessário para rodar ali a sua aplicação. Então se 1 contêiner ele começa a ficar muito grande, ele perde ali o sentido da sua existência, então quanto menor melhor. Só que às vezes pra você ter 1 arquivo que é realmente aquele arquivo que você precisa e quer executar no contêiner docker, você tem que ter 1 parafernália ali de bibliotecas rodando né? Às vezes por exemplo pra rodar ali 1 ferramenta em node J S tem que ter todo 1 node modos ali ao lado.

**[03:43]** Então assim, às vezes para ter 1 resultado que é 1 binário, você precisa de umas ferramentas gigantescas, umas pastas gigantescas, que no final elas não vão nem ser utilizadas. Então o que que a gente faz? A gente roda 1º num contêiner tudo aquilo que a gente precisa e no 2º contêiner que é o nosso contêiner de utilização final, a gente só copia esse cara que a gente queria do 1º contêiner e joga pro 2º. E esse é 1 exemplo que a gente tem aqui na documentação oficial da Docker, que é né, eu estou pegando aqui 1 imagem bem pequenininha que são as famosas Então a eles chamam que é a imagem mais leve possível de docker, então por isso que você vai ver Python, porque a galera geralmente fala que são as menores imagens né eles chamam de Então, como né, que vai ser o cara ali que ele vai só construir esse cara, esse artefato final pra gente. No ele vai rodar aqui, beleza. Aí do né, eu estou eu estou fazendo 1 para essa imagem do eu vou fazer o 1. Então, por que que é multistege build? Porque eu estou fazendo várias etapas de 1º eu peguei a imagem, usei de base, dei o apk, estou adicionando aqui 1 1 biblioteca Buildbase, aí agora eu vou rodar o meu código, vou fazer aqui o meu 1 ponto c p né eu estou copiando ali da minha máquina pra dentro do meu contêiner e estou rodando ali a a minha aplicação, estou rodando ela aqui g mais

**[05:24]** mais menos o binário blá blá. Só que aí depois eu quero pegar esse cara aqui e quero jogar numa outra imagem então vou fazer o seguinte né builder como de 2 aí eu vou pegar o source 2 então eu tô dando 2 coisas 1 1 arquivo 1 e 1 arquivo 2 separado porque se eu buildar eles juntos a imagem vai ficar tudo junto vai ficar 1 imagem muito maior então eu tô rodando eles separadamente né então aqui também tem outros exemplos né eu tô usando 1 imagem Ubuntu como base aí aqui é stage 1 stage 2 né E aí como que funciona esse cara aqui então tem alguns exemplos aqui em em né esse é o exemplo em também na verdade esse aqui não está nem com stages né.

---

← [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-1)](../m08/d06-m08-a01-eficiencia-extrema-no-ciclo-de-entrega-pt-1.md) · [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-3)](../m08/d06-m08-a03-eficiencia-extrema-no-ciclo-de-entrega-pt-3.md) →
