---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Ambientes virtuais"
aula: 1
titulo: "O que é um ambiente virtual"
duracao: "04:40"
status: transcrita
conteudo_id: 694
video_id: "7d6f7b57-2e3c-4534-9882-50316fc51c15"
temas: []
---

# O que é um ambiente virtual

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Ambientes virtuais](as22-m04-ambientes-virtuais.md)

← [Quiz – Entendendo e configurando IDEs](../m03-entendendo-e-configurando-ides/as22-m03-a07-quiz-entendendo-e-configurando-ides.md) · [Criando e ativando seu ambiente virtual](../m04-ambientes-virtuais/as22-m04-a02-criando-e-ativando-seu-ambiente-virtual.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Fala galera, beleza? Eu vim aqui pra avisar pra vocês que o curso na verdade não acabou. Eu tô aqui no futuro, um pouco depois das outras aulas que a gente gravou. Na verdade a gente fez uma atualização desse curso aqui, a gente adicionou algumas aulas a mais. Principalmente porque a gente sentiu que a gente poderia explicar alguns outros conceitos, muito baseado também no feedback de vocês, nas dúvidas que vocês geralmente apresentam em algumas aulas. Então a gente resolveu realmente adicionar um conteúdo a mais nesse curso em função disso. Esse é um conteúdo um pouquinho mais complexo, não muito complexo, mas provavelmente vai fazer um pouco mais de sentido quando vocês já tiverem alguma experiência prática com Python e se depararem com alguns dos problemas que eu vou apresentar aqui nessas próximas aulas. E o primeiro conceito que eu quero abordar aqui com vocês é o conceito de ambiente virtual.

**[00:45]** E antes de tentar mostrar ou explicar pra vocês como é que a gente utiliza o ambiente virtual em Python, eu quero que vocês entendam pra que ele serve, por que a gente sentiu a necessidade de surgir com esse conceito, essa ideia de ambiente virtual. Então imagine aqui que vocês têm Python na versão 3.12 instaladas no computador de vocês e vocês vão querer trabalhar num projeto com essa versão. E aí vocês querem utilizar o Pandas, então vocês vão lá e vão dar pip e instalar o Pandas. E na época que vocês estavam desenvolvendo o código, a versão mais recente, digamos, era a versão 1.5.0. Até não sei se isso fazia sentido temporalmente, é só um exemplo, tá? Mas então vocês estão com Python 3.12 e com o Pandas versão 1.5 instalada no computador de vocês. E com isso vocês conseguem construir um projeto de vocês, aqui eu estou chamando de projeto A, usando essa versão do Pandas e tudo está funcionando muito bem.

**[01:33]** Aí em algum momento no futuro, depois de meses ou talvez depois de anos, chega um colega de vocês, um amigo de vocês e fala Cara, desenvolvi um outro projeto aqui em Python muito legal, que é utilizando o Pandas também e eu quero te passar esse código aqui pra que tu possa executar e ver o projeto rodando também. E aí o teu amigo fala, bom, eu instalei também o Python 3.12 e é essa a versão que eu estou utilizando aqui pra rodar o projeto. Beleza. E aí vocês pegam o código deles, passam pro computador de vocês e aí percebem que o código não está rodando. O que está acontecendo aqui? Ah, o problema é que na época que o amigo de vocês estava fazendo o código deles, a versão do Pandas já estava atualizada pra 2.2.1. Então quando ele deu aquele mesmo comando de pip install, agora instalou essa versão 2.2.1. E o que vocês podem fazer nesse caso? Bom, vocês poderiam pensar em rodar aqui o comando pra atualizar.

**[02:19]** Seria pip install tracinho tracinho upgrade pandas, que aí ele vai atualizar a versão de Pandas de vocês. Beleza, agora vocês estão com a versão mais recente e vão conseguir rodar o projeto. Mas qual é que é o problema aqui? Vocês já devem ter se dado conta, agora o projeto antigo de vocês, de Pandas, não vai funcionar porque está na versão incompatível. Ele foi criado pra versão 1.5.0 do Pandas. E aí vejam que vocês, nessa forma, não tem muita solução. Ou vocês pegam a versão mais recente e rodam o código do amigo ou vocês ficam na versão mais antiga e rodam o código de vocês. Ou, claro, vocês tem que ajustar o código, mas isso é um trabalho chato. Ninguém quer ter que ficar ajustando o código em detalhezinhos por causa da versão de outra biblioteca. O ideal, vocês vão parar e pensar agora, seria ter alguma coisa desse tipo aqui. Eu tenho o Python 3.12 instalado no meu computador e eu tenho, de alguma forma, associado com o projeto A, que eu quero rodar esse projeto com o Python 3.12, mas com Pandas na versão 1.5.

**[03:12]** E eu também quero associar o projeto B, dizer, de alguma forma, que eu quero rodar esse projeto com o Python 3.12 e com Pandas agora na versão 2.2.1. E é exatamente esse problema aqui que o ambiente virtual resolve. Então, os VENVs, como eles são comumente chamados, eles são exatamente isso. É uma cópia, como se fosse da instalação de Python de vocês, onde nessa cópia vocês podem instalar bibliotecas. É como se a cópia estivesse começando do zero. Então, qualquer biblioteca que vocês pegarem e instalarem, vocês estão instalando naquela nova instalação zerada, por assim dizer. E claro que aqui é um exemplo bobinho, a gente está falando só de uma biblioteca, mas imaginem se vocês tiverem projetos grandes realmente, onde vocês têm 10, 20 bibliotecas dentro de um mesmo projeto. É muito útil, muito importante a gente conseguir separar e dizer, bom, para esse projeto aqui, eu preciso dessas e dessas bibliotecas nessas versões específicas.

**[04:02]** E eu tenho certeza que desse jeito o código vai rodar. E já para o projeto B, as dependências são essas. Para o projeto C, as dependências são essas. E eu consigo criar, ir criando e modificando esses ambientes virtuais, conforme eu for precisando, de acordo com os projetos que eu estou trabalhando. Então, em resumo, galera, é isso. Ambiente virtual é uma forma de a gente ir criando cópias da nossa versão de Python dentro do computador, e em cada uma dessas cópias, instalando bibliotecas ou dependências específicas para aquele projeto que a gente está trabalhando naquele ambiente. E agora, na próxima aula, eu quero mostrar para vocês os comandos de como é que a gente cria e como é que a gente trabalha com esses ambientes virtuais. Vamos lá.

---

← [Quiz – Entendendo e configurando IDEs](../m03-entendendo-e-configurando-ides/as22-m03-a07-quiz-entendendo-e-configurando-ides.md) · [Criando e ativando seu ambiente virtual](../m04-ambientes-virtuais/as22-m04-a02-criando-e-ativando-seu-ambiente-virtual.md) →
