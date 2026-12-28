---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Prevendo preços de apartamentos com Machine Learning"
aula: 6
titulo: "Correlação"
duracao: "02:49"
status: transcrita
conteudo_id: 1926
video_id: "816cff8f-bef1-4c73-9616-b85ca1b92f2f"
temas: []
---

# Correlação

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Prevendo preços de apartamentos com Machine Learning](da20-m02-prevendo-precos-de-apartamentos-com.md)

← [Finalizando a análise exploratória dos dados](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a05-finalizando-a-analise-exploratoria-dos-dados.md) · [Análise de correlação nos dados](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a07-analise-de-correlacao-nos-dados.md) →

Material: <https://drive.google.com/file/d/1-8weX1aN-ua3VGBGLWjNuFamtkFwv7aK/view?usp=sharing>

## Transcrição

**[00:00]** Eu fiz uma pequena pausa no nosso projeto só pra explicar pra vocês um pouquinho do conceito de correlação. A gente diz em ciência de dados que duas variáveis estão correlacionadas quando a gente consegue observar um movimento simultâneo das duas variáveis no tempo. Então tem alguns exemplos bem bobos do dia-a-dia que eu posso trazer aqui. Por exemplo, imaginem um homem que quanto mais cresce, maior o tamanho do sapato dele. Uma mulher, quanto maior o cabelo dela, mais shampoo ela precisa. Quanto mais gasolina no tanque de um carro, mais longe ele pode ir. Todas são coisas bem básicas do dia-a-dia, vocês podem perceber que existem centenas de milhares delas por aí, mas que a gente diz que estão positivamente correlacionadas, ou seja, a gente consegue ver uma relação onde as duas andam no mesmo sentido. Quando as duas vão no mesmo sentido, se uma cresce, a outra cresce, a gente diz que há essa correlação positiva. Mas um detalhe importante que vocês têm que perceber é que nem sempre a gente pode concluir quando a gente observa correlação positiva que há uma causalidade entre as duas coisas.

**[00:58]** O que é causalidade? É quando uma coisa causa a outra. Na matemática existe uma forma da gente medir isso, na ciência de dados a gente pode trabalhar nisso depois, para poder metrificar quando a gente pode concluir que uma causou a outra. Então existe uma diferença. No mercado financeiro, às vezes acontecem alguns movimentos onde a gente consegue ver, por exemplo, ações de uma certa empresa de um setor, vou dar um exemplo aqui, Magazine Luiza, por exemplo, a gente vê ao longo do dia, às vezes, Magazine Luiza subindo, ou seja, o setor de varejo subindo e vai olhar para o preço de outra varejista, sei lá, B2W, subindo também ao mesmo tempo que a Magazine Luiza subiu. Eventualmente, a gente conclui que há uma correlação entre as duas, mas eu não posso dizer que foi o aumento de uma que causou o aumento de outra ou vice-versa. Para poder concluir isso, eu precisaria de mais técnicas, técnicas mais profundas.

**[01:45]** Na vida real, por exemplo, é muito comum a gente ver que pessoas que não se exercitam também têm menos disposição, mas eu posso dizer que ela não tem disposição porque ela não se exercita, ou vice-versa, ou contrário, é só importante guardar esse conceito, que muitas vezes existe correlação, mas eu não posso concluir que há causalidade de uma coisa para a outra. Aqui no nosso projeto, eu vou só fazer uma análise de correlação para vocês, vocês darem uma olhadinha para a gente refletir sobre o que está acontecendo, porque pela dinâmica da coisa, de certa forma, a gente consegue concluir uma causalidade, mas guardem isso na cabeça, que nem sempre é possível. Um conceito inverso seria a gente falar sobre correlação negativa, ou seja, quanto mais uma pessoa se exercita, menor o peso dela, ou como eu citei na bolsa de valores, também tem um exemplo, quando às vezes os preços das ações sobem e o preço do dólar cai.

**[02:35]** Então, quando as variáveis têm uma forte tendência de uma ir no sentido da outra, a gente diz que existe uma correlação negativa. Então, vamos voltar para o nosso projeto agora, que esse conceito é importante vocês já terem.

---

← [Finalizando a análise exploratória dos dados](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a05-finalizando-a-analise-exploratoria-dos-dados.md) · [Análise de correlação nos dados](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a07-analise-de-correlacao-nos-dados.md) →
