---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos Não Supervisionados"
modulo: "Os modelos de aprendizado não supervisionado"
aula: 6
titulo: "Mixture Models"
duracao: "03:12"
status: transcrita
conteudo_id: 1988
video_id: "5d3c7dae-2c3e-4ac8-a918-57b3be9727e7"
temas: []
---

# Mixture Models

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos Não Supervisionados](../da23-modelos-nao-supervisionados.md) › [Os modelos de aprendizado não supervisionado](da23-m01-os-modelos-de-aprendizado-nao.md)

← [Elbow Method (O método do cotovelo)](../m01-os-modelos-de-aprendizado-nao/da23-m01-a05-elbow-method-o-metodo-do-cotovelo.md) · [Definição matemática dos mixture models](../m01-os-modelos-de-aprendizado-nao/da23-m01-a07-definicao-matematica-dos-mixture-models.md) →

Material: <https://drive.google.com/file/d/1WqC2DVJD1ZEkNE5sDrOrXLQtgDuGKkjF/view?usp=sharing>

## Transcrição

**[00:00]** Algoritmo de K-Means, que a gente acabou de estudar agora há pouco, ele é, sem sombra de dúvida, um dos algoritmos de aprendizado não supervisionado mais comuns, mais tradicionais, eu diria. Por conta da sua simplicidade, ele consegue se adequar a certos dados de forma muito fácil e é muito natural para a gente conseguir visualizar para a resposta dele e entender o que o algoritmo aprendeu. Só que é claro que essa simplicidade dele vem com o custo, também, dele não conseguir representar perfeitamente todos os conjuntos de dados que a gente vê na prática. Na vida real, os dados se comportam de forma muito mais estranha e, na grande maioria das vezes, a gente precisa de ferramentas matemáticas mais sólidas e que consigam lidar com a incerteza dos dados de uma forma mais precisa. Vamos olhar, por exemplo, para um conjunto de dados específico aqui, que está muito bem segmentado, a gente teria com clareza um cluster aqui e um cluster aqui.

**[00:45]** Um algoritmo de K-Means conseguiria facilmente detectar que esse cluster aqui está centrado aqui e esse cluster está centrado aqui. O grande problema é, ele está esperando que os meus clusters tenham iguais varianças, ou seja, o tamanho aqui da zona que comporta esse cluster deveria ser igual para esse e para esse caso. Porque se, por ventura, eu apagasse o meu centroide aqui, apaguei alguns pontos juntos, mas se eu apagasse o meu centroide aqui e aqui, e se meus dados não estivessem dispostos dessa forma, mas estivessem dispostos assim, por exemplo, ele não conseguiria entender que essa zona aqui, ou seja, a zona de intersecção, existe uma incerteza sobre onde os pontos pertencem. Porque, muito provavelmente, a gente olhando dessa forma, a gente consegue imaginar que, bom, talvez esse processo que esteja gerando aqui os valores verdes, ele tenha uma amplitude maior do que o processo que está gerando os pontos em vermelho.

**[01:40]** Então, provavelmente, essa zona aqui, a gente não tem certeza sobre de quem pertence essa intersecção. E o algoritmo de K-means vai ser muito direto, o ponto na divisão vai pertencer à distância mais próxima do centro. Nesse tipo de problemas, que é onde reside a maior parte dos dados, a gente precisa de um algoritmo probabilístico, que vai nos dizer qual a probabilidade que ele acha que os pontos pertençam a um ou a outro cluster. Qual que é a amplitude desses clusters? Como que eles estão distribuídos? Provavelmente pode ser que a gente veja, na prática, dados que estão dispostos dessa forma. Esse modelo aqui, a gente consegue entender que, de certa forma, existe um cluster aqui, existe uma certa relação entre eles. Mas um algoritmo de K-means não. E o algoritmo de K-means não é o único que se comporta dessa forma. Existem muitos outros algoritmos que, de certa forma, derivam do K-means ou que se comportam de forma parecida.

**[02:28]** Por isso que eu achei não tão interessante mostrar para vocês no curso. Porque eu mesmo, sempre que eu quero trabalhar com algoritmos não-desprisionados, eu uso o K-means ou começo por ele. E se eu precisar de alguma solução mais profunda, mais complexa, ou eu uso as variações deles, ou eu uso o que a gente vai estudar agora, que seriam os modelos misturados. Eu prefiro dar o termo em inglês, que é onde vocês vão encontrar mais respostas na internet, mais artigos, mais livros. Seriam os mixture models. E a gente vai começar estudando, especificamente, um tipo de modelo de mistura, ou os mixture models, chamados Gaussian mixture models, que são modelos misturados que seguem uma distribuição gaussiana. Vamos entender o que a gente está falando na próxima aula.

---

← [Elbow Method (O método do cotovelo)](../m01-os-modelos-de-aprendizado-nao/da23-m01-a05-elbow-method-o-metodo-do-cotovelo.md) · [Definição matemática dos mixture models](../m01-os-modelos-de-aprendizado-nao/da23-m01-a07-definicao-matematica-dos-mixture-models.md) →
