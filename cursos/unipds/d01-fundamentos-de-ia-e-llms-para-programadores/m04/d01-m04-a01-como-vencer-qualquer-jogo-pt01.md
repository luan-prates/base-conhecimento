---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Fundamentos de IA e LLMs para Programadores"
modulo: "Módulo 04"
aula: 1
titulo: "COMO VENCER QUALQUER JOGO PT01"
formato: video
duracao: "04:57"
status: transcrita
video_id: "697ca26151dbcb65f7b75b51"
temas: []
---

# COMO VENCER QUALQUER JOGO PT01

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Fundamentos de IA e LLMs para Programadores](../d01-fundamentos-de-ia-e-llms-para-programadores.md) › [Módulo 04](d01-m04.md)

← [COMO FUNCIONAM SISTEMAS DE RECOMENDAÇÃO PT07](../m03/d01-m03-a07-como-funcionam-sistemas-de-recomendacao-pt07.md) · [COMO VENCER QUALQUER JOGO PT02](../m04/d01-m04-a02-como-vencer-qualquer-jogo-pt02.md) →

## Transcrição

**[00:08]** Bom, somos web developers e no dia a dia raramente vamos ter que treinar o modelo do 0 como fizemos nas aulas anteriores. Geralmente usamos módulos prontos web APIs e mais e somente integramos no nosso sistema, pra esse módulo eu trouxe algo bem interessante, você vai ensinar 1 algoritmo como jogar sozinho num jogo de tiro acertando patos e zerando o game. O jogo é 1 dos que fez bastante parte da minha infância o Duck Hunt 1 jogo que eu joguei muito do Poly Station que você tinha 1 pistola e tinha que acertar os patos na TV esse jogo inclusive eu já havia feito 1 demonstração usando os sensores do celular pra controlar a mira e atirar nos patos mas eu queria mesmo era entender como 1 programa poderia jogar sozinho então eu trouxe isso aqui pra você. Minha primeira tentativa foi criar 1 rede neural pra ensinar o algoritmo o que que é 1 pato e como atirar nele mas me deu 1 super trabalho não tive 1 acurácia tão boa nos resultados. Foi aí que eu chamei 1 amigo Hugo Zanini que foi crucial pra que eu conseguisse fazer esse projeto. No momento que eu gravei esse vídeo, o Hugo é especialista em machine learning e assim como eu, vem sendo reconhecido pelo Google como Google Developer expert. Eu realmente conheci o Hugo depois que saiu esse artigo dele no próprio site do TensorFlow onde ele treinou 1 modelo pra identificar produtos de 1 prateleira usando apenas o celular, rodando 100 por 100 no navegador e offline. Indo na mesma linha ele treinou 1 outro modelo para detectar prateleiras vazias e esse sem dúvida foi 1 dos mais interessantes para mim. Olhando o artigo dele ele usou o modelo chamado Yolo que é 1 sigla para Youon e look Wons ou em português você olha somente 1 vez. É 1 modelo interessante onde você envia

**[01:49]** 1 imagem e ele retorna todos os objetos encontrados nela. E esse modelo foi treinado com mais de 300000 imagens identifica mais de 80 categorias de objetos como carros bicicletas animais mala equipamento esportivo e mais ele foi feito originalmente em Python usando o framework PyTorch muito popular na comunidade de engenharia de machine learning que assim como os exemplos dos artigos do Hugo você pode converter pra tensorFlow Js e rodar em navegadores. Isso que é incrível você consegue pegar o trabalho realizado por outras comunidades adaptálo, adicionar mais dados se quiser, criar novas classes de objetos e executar direto no navegador, coisa que só JavaScript faz. Vamos entender a lógica que eu usei aqui, o Duck Hunt tem patos voando e vários objetos, não podemos atirar em áreas que não contenham patos como árvores ou fundo a grama e etc então a primeira coisa que o Hugo fez quando eu falei pra ele desse projeto foi tirar 1 print do cenário e mandar pra algum modelo de detecção de objetos e esse aí foi o resultado. O modelo reconheceu os patos como kite ou pipa em português não é necessariamente 1 pipa mas ele conseguiu identificar todos os alvos como se fossem pipas o que pra nós é o suficiente. 1 vez que o modelo detecta 1 objeto ele devolve as coordenadas do que ele previu eu envio essas coordenadas de volta pro jogo e efetuo o disparo isso aqui mano ficou fenomenal então é exatamente isso que você vai fazer enviar imagens para o modelo detectar as pipas e disparar contra elas assim o nosso algoritmo joga sozinho e ainda zera o game. O mais legal dessa Demo é que anos luz mais simples do que o exemplo dos modos anteriores e é isso que eu quero seguir aqui no treinamento

**[03:30]** te mostrar a base das ferramentas depois ir simplificando usando o que tem pronto mas com você entendendo perfeitamente o que está rolando. Bom acho que está na hora de cair no código né? Pra esse projeto eu fiz 1 fork do projeto do Math ele recriou o jogo usando JavaScript e agora ele roda inteiramente no navegador. No momento que eu gravo esse vídeo o projeto só pode ser executado em versões antigas do Node JS como Node JS 8 isso porque a última vez que ele mexeu no projeto fazem mais de 5 anos. Eu fui lá como todo usuário de Open Source atualizei todo o projeto ajustei tudo que mudou nas bibliotecas de lá e já criei esse pulry quest com 1 cacetada de alterações mano será que ele vai aprovar? Esse jogo foi feito usando PIXJS 1 biblioteca bem legal pra criar jogos 2D eu naveguei no códigofonte entendi as mecânicas e estendi o game pra ter 1 mira, assim a gente consegue ver exatamente onde a IA tá tirando. Eu já deixei tudo bem mastigado pra que foquemos apenas na parte de identificação de objetos. Esse template inicial já tá aqui na descrição, então você baixa ele, abre no seu editor de código porque eu já vou te mostrar como tudo vai funcionar. Nele eu já tomei a liberdade de baixar o modelo iolo pra detecção de objetos pra facilitar também a nossa demonstração. Deixa eu te mostrar então como o template funciona e o que que eu já deixei pronto pra em seguida alterarmos, e você entender o quão poderoso é isso.

---

← [COMO FUNCIONAM SISTEMAS DE RECOMENDAÇÃO PT07](../m03/d01-m03-a07-como-funcionam-sistemas-de-recomendacao-pt07.md) · [COMO VENCER QUALQUER JOGO PT02](../m04/d01-m04-a02-como-vencer-qualquer-jogo-pt02.md) →
