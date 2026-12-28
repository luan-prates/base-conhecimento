---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 11
titulo: "Recomendações automáticas de correções"
duracao: "10:59"
status: transcrita
conteudo_id: 16710
video_id: "bbbf856d-edaf-459a-893a-ac8d1522be4b"
temas: []
---

# Recomendações automáticas de correções

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Usando a ferramenta online do Docker Scout](../m08-docker-scout/f405-m08-a10-usando-a-ferramenta-online-do-docker-scout.md) · [Boas práticas na correção das vulnerabilidades](../m08-docker-scout/f405-m08-a12-boas-praticas-na-correcao-das-vulnerabilidades.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o recurso Recommendations do Docker Scout. Agora, nesse ponto do capítulo, nós já entendemos os fundamentos por trás de uma vulnerabilidade. Chegou a hora de nos preocuparmos em como solucionar. E a solução não é tão linear assim quanto atualizar um componente ou uma biblioteca. Porque a vulnerabilidade pode já ter vindo através da imagem base, como essa que está sendo usada na nossa imagem nestjs. Nós estamos utilizando o Node23 Slim, que é esse 23 Bookwork, que acaba sendo um Debian. Essa imagem base já tem uma série de vulnerabilidades. 5 altas, 11 médias e 12 baixas. Nossa imagem final já está incorporando essas vulnerabilidades.

**[01:03]** não tem o que fazer. Mesmo que tenha um pacote do ecossistema apt que você tente fazer a atualização de forma manual, se tiver a correção, nós teríamos que olhar isso aqui, a imagem em base já tem essas vulnerabilidades e isso pode trazer insegurança para o nosso ecossistema. Claro, às vezes o pacote vulnerável não está sendo utilizado. Aí nós teríamos que analisar a imagem, o software, para ver se, de fato, aquele pacote ali não é utilizado. Aí, num report com um service, por exemplo, colocaríamos ali uma justificativa que a vulnerabilidade está presente, mas que ela não afeta. Mas a questão é que não adianta você fazer a correção, sendo que a imagem em base já incorpora. Então, esse recurso de Recommendations nos ajuda a ter uma lista de imagens compatíveis mais atuais para que nós possamos fazer essa correção. Mas também, diante do seu Dockerfile, podemos ter algumas recommendations de mudanças que podem ser feitas. Nós conseguimos ver essas recommendations através do Docker Desktop, do CLI e da ferramenta online do Docker Scout. Aqui pelo Docker Desktop, Clicando em Recommended Fixes, ele não mostra nenhuma recomendação para a imagem final, mas mostra recomendação para a imagem base. Aqui em Change Base Image, ele mostra qual é a minha imagem corrente, mas que eu posso atualizar para 24 slim e 22 slim.

**[03:00]** Se eu atualizar para 24 slims, eu reduzo 4 vulnerabilidades altas, 10 vulnerabilidades médias e 12 vulnerabilidades baixas. Então, já é um ganho substancial. Agora, se eu mudar pra 22, deu o mesmo resultado. Então, no momento aqui ele mostra esse cenário. É algo muito comum nessas imagens, no caso do Node com o Debian, que a gente tem essas vulnerabilidades. Então não tem pra onde correr, mas já é bem legal. Aqui no terminal, nós conseguimos fazer a mesma coisa através do docker-scout-recommendations, passando a imagem. Ele vai mostrar exatamente o mesmo resultado. Então, ele está falando que a imagem base foi detectada, aí ele vai mostrar aqui a recomendação, que nós podemos usar uma imagem mais atual. Esse bookworm-slim vai acabar sendo o 24, que ele tinha recomendado anteriormente.

**[04:08]** então ele está dizendo aqui que essa imagem é conhecida também como 2408 ou 24 slim na verdade seria legal ter exatamente uma versão mais fina, mais detalhada do que colocar 24 slim que ela pode se atualizar e trazer problema para o software Então vamos chegar aqui no dockerfile, vou colocar o 2480 slim nas três. Vou até fazer isso aqui de forma mais eficiente, porque eu estou usando nos três steps a mesma imagem, então eu já tenho menos vulnerabilidades nelas.

**[04:57]** Vou rodar o docker build x bake, que é o que a gente já tinha feito bastante nas outras aulas, é a mesma coisa. Ele vai terminar o processo, como vai gerar uma imagem que não tem o namespace argentina-luiz, eu vou gerar a tag com o docker tag. E agora, vou fazer o... Enquanto isso, podemos analisar a imagem novamente e veremos que ela terá menos vulnerabilidades. Acredito que o push já esteja...

**[05:49]** Terminando. Pronto. Então agora nós temos muito menos vulnerabilidades. De alta, somente uma. Apesar que tem uma crítica na nossa imagem. Temos mais recomendações de imagem em base. Ele mostra o 22 Slim, que foi criado até mais dias, há 19 dias. Enquanto o 24 é 6, mas não vai ter diferença. Aí, obviamente, essa é uma decisão em relação ao contexto do seu software. Mas, mesmo assim, podemos pensar, poxa, mas eu vou ficar com essas vulnerabilidades aqui? Nós só temos agora, no momento, essa alta. Vamos dar uma olhada nela. Essa pan, ela está sendo adicionada na imagem base, não tem uma versão de correção. A possibilidade de alguém explorar é extremamente baixa nos próximos 30 dias. E também ela só fica... Ela não está na frente nem de 1% com o percentile que nós já tínhamos visto, apesar dela ser alta. Então, cuidado com um falso positivo.

**[07:18]** provavelmente ao fazer um relatório oficial que inclusive ele está mostrando a vulnerabilidade aqui na parte de doc não estaria afetando o software então não necessariamente ter uma vulnerabilidade significa que vai acontecer alguma coisa no seu software mas obviamente tem essa brecha lá Mas podemos pensar assim, mas eu quero uma imagem, quero limpar tudo, deixar tudo zerado. Para o caso do Node, vamos aqui no Docker Hub do Node.js. Temos outros modelos de imagem com menos vulnerabilidades. Mas Slim, Debian, sempre vai acabar tendo algum tipo de vulnerabilidade. O que nós teremos aqui com menos vulnerabilidades vai ser o alpine. O alpine vai ser sempre esse padrão.

**[08:33]** A não ser que tenha imagens mais antigas que vão ter tudo zerado ou menos, mas sempre vão ter duas ou três vulnerabilidades baixas, mas existem até algumas que tem algumas altas. Vamos pegar essa 243.21. A imagem do Node em si não tem nada. É a imagem base, que é o próprio Alpine. eu tenho uma vulnerabilidade em relação ao executável do BizBox. Dá para ver os vetores de ataque através do CVSS. Não temos nenhuma informação nesse sentido, mas temos um detalhe aqui sobre a questão de TAF.

**[09:24]** que é uma vulnerabilidade que tem uma chance muito baixa de ser explorada nos próximos 30 dias. É quase 0%. E ela está... Lá mais embaixo do que em cima, ela está lá bem embaixo em relação a lista de vulnerabilidade 0.04% Então por isso que entender todo esse ambiente é importante, poderíamos fazer então essa mudança para uma imagem alpine Agora se quisermos ter ainda algo mais absurdo, aí nós já falamos, tem as imagens distros são distribuídas lá pela Google, ou outra imagem também. Mas aí você passa o Docker Scout, faz essa análise, então essa escolha da imagem base passa também por quais riscos você está disposto a correr. Então é preciso olhar todo esse cenário.

**[10:26]** para entender qual imagem vai se adequar melhor ao contexto. Mas não tem o que fazer. Se você tem a imagem base, você acaba incorporando essas vulnerabilidades. Antes de encerrar a aula, só queria mostrar que ele vai atualizar aqui também, né? Ela continua com o rank D. Aqui são 12, tá certinho. Só queria confirmar. Se está ok, mas caiu o número de vulnerabilidades.

---

← [Usando a ferramenta online do Docker Scout](../m08-docker-scout/f405-m08-a10-usando-a-ferramenta-online-do-docker-scout.md) · [Boas práticas na correção das vulnerabilidades](../m08-docker-scout/f405-m08-a12-boas-praticas-na-correcao-das-vulnerabilidades.md) →
