---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Lendo diferentes tipos de arquivos"
aula: 6
titulo: "Lendo e Escrevendo Arquivos Pickle"
duracao: "12:19"
status: transcrita
conteudo_id: 1229
video_id: "cbca06a9-3de5-4460-ad90-021264cf987b"
temas: []
---

# Lendo e Escrevendo Arquivos Pickle

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Lendo diferentes tipos de arquivos](da34-m03-lendo-diferentes-tipos-de-arquivos.md)

← [Lendo e Escrevendo Json](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a05-lendo-e-escrevendo-json.md) · [Lendo e Escrevendo Arquivos XML](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a07-lendo-e-escrevendo-arquivos-xml.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos a mais uma aula do nosso curso, e nessa aula a gente vai tratar de arquivos pickle. Não sei se vocês já ouviram falar dos tais arquivos pickle, mas eles são bastante utilizados na programação Python, e é um conceito importante vocês aprenderem. Os arquivos pickle são bastante utilizados porque eles são capazes de armazenar objetos serializados de Python. E acredito que vocês não tenham entendido essa explicação, essa frase curta, mas eu vou mostrar pra vocês com exemplos, eu acredito que vai ficar mais fácil de entender. Então vamos lá para o código. A gente vai começar com uma lógica invertida. Todas as aulas que a gente viu até agora, a gente começava sempre lendo arquivos, e nessa a gente vai começar salvando o arquivo.

**[00:45]** Por que isso? Porque já ao salvar vocês começam a ver um pouco do poder do pickle. Digamos que a gente tenha alguns objetos em Python. minhaLista2, por exemplo, meuDict igual a A, B, 2. E a gente gerou essa lista aqui, e esse dicionário, esses objetos, são objetos, né, instâncias da classe dicionária e instâncias da classe lista. A gente já gerou isso anteriormente, e agora a gente quer salvar esses dados, mas a gente não quer transformar em uma string, em um texto, por exemplo, porque depois a gente vai ter que decodificar todo aquele texto, pode ser trabalhoso.

**[01:35]** A gente não quer colocar numa planilha, porque a gente vai ter que decodificar aquela planilha, e vai ser trabalhoso. A gente quer uma forma fácil de que quando a gente salve em dicionário, a gente já retorna em dicionário. Quando a gente salve uma lista, já retorna em uma lista. Então pra isso a gente pode utilizar a pickle. Vocês podem ver que a gente já importou o módulo pickle aqui em cima, é um outro módulo da biblioteca padrão de Python, não precisa ser instalado. Como é que a gente salva esses dados? If open, acho que acredito que vocês já têm um plano. Ah, uma coisa importante, antes de qualquer coisa. from pathlib import path. pasta atual igual a path do file.parent.

**[02:32]** Vou deixar isso aqui aqui em cima, que vai ficar mais fácil, a gente vai utilizar diversas vezes. If open na pasta atual, vou salvar uma pasta que eu já criei aqui, que está vazia no momento, chamada pickles. pickles barra minha lista.pickle Não precisa desse ponto pickle, mas é sempre bom a gente ter a extensão pra depois, na hora que eu for organizar os nossos dados, saber que este arquivo em específico é um ponto pickle. Mas não há necessidade de colocar a extensão neste caso. Aqui, como módulo, obviamente a gente vai usar o w, mas algo especial, a gente vai usar o wb.

**[03:19]** O b significa que a gente está escrevendo um arquivo em bytes, e é exatamente isso que o pickle faz, ele pega aquele objeto, serializa e escreve em bytes aquele objeto. Ou seja, a gente não vai conseguir ler aquele objeto, porque ele vai estar numa linguagem de máquina, bytes é a linguagem da sua máquina. O ser humano não consegue interpretar de uma forma fácil bytes, teria como, é uma linguagem, então a gente consegue ler o que tem ali, mas é algo difícil de ser interpretado. Aí, em geral, quando a gente vai ler, a gente não vai entender bolhufas nenhuma do que está ali. Mas só pra vocês saberem, pickle funciona com bytes, então a gente sempre vai ter que ter o b no final, quando a gente for ler, a gente vai ter que ler com rb, a gente vai mostrar isso depois.

**[04:08]** Agora é pickle.dump, a minha lista, e f. Tá, simples assim, vamos rodar. Está aqui a minha lista. Vou fazer a mesma coisa para o meu dict, para vocês verem, vou substituir aqui. Estou utilizando o ctrl-d para substituir mais de uma vez, e substituiu ao mesmo tempo. Então, o meu dict, meu dict, vamos lá, salvou o meu dict. Perfeito. Salvamos, e eu falei pra vocês que ele vai salvar exatamente o objeto que a gente tinha, então ele vai salvar uma lista e vai salvar o dicionário.

**[04:56]** Vamos ver se de fato foi isso que aconteceu. Como é que a gente lê? Vamos até copiar aqui. Só que agora a gente não vai escrever, a gente vai querer ler os bytes. E como é que a gente lê um arquivo pickle? Minha lista lida, só pra mostrar que estou lendo outra coisa e não a mesma. Pickle.loadf. E agora a mesma coisa para o meu dict. E vamos fazer um print da minha lista lida.

**[05:47]** Print do type da minha lista lida. Então o que a gente espera aqui, gente? A gente espera que no type seja a lista, e a gente espera que os valores da lista sejam 0, 1, 2. Então vou dar, tá aqui, uma classe lista, uma instância de uma classe lista, e os valores. Se a gente colocar o meu dict também, a gente espera que seja um dicionário, e os valores é a1, b2. Tá aqui, dicionário 1, b2. Então vocês podem ver que vocês podem salvar qualquer coisa com o pickle, sem se preocupar da forma que ele está, que aquele dado está no momento, só salvar para recuperar aquele dado no momento que vocês precisarem.

**[06:35]** Legal? Então agora eu vou mostrar um exemplo um pouquinho mais avançado pra vocês terem uma ideia maior da capacidade de pickle, porque é interessante utilizá-lo. Digamos que eu tenha uma classe aqui, desenvolvi uma classe, tá? Não sei se vocês já sabem sobre orientação a objetos, se não souberem, não tem problema, tá? Vocês olhem por curiosidade, mas quem já sabe vai entender o que eu estou fazendo aqui. Self, vou dizer que é uma classe pessoa, que tem um nome e uma idade, tá? Self.nome igual a nome, self.idade igual a idade.

**[07:26]** Death, quem sou eu? Pergunta clássica da filosofia. Claro que você não é só nome e sua idade, você é muito mais do que isso. Repente. Eu sou self.nome e tenho self.idade. Perfeito, agora a gente vai criar uma instância dessa classe, chamada instância jo. Igual a uma pessoa que se chama João e tem 31 anos, assim como eu.

**[08:20]** Vamos perguntar para o João quem ele é. Instância.tem sou eu, perfeito. Eu sou o João e tenho 31 anos, perfeito. Legal, e agora olha o que a gente pode fazer de interessante com o pico. Então a gente pode pegar essa instância João que a gente já criou, digamos que a gente já tenha feito várias operações, colocado diversos dados no João e o João já faz várias coisas diferentes, e a gente pode salvar ela com o pico.

**[09:09]** Como é que a gente faz isso? Vamos fazer com calma, não vou copiar o código anterior para vocês se relembrarem também. Pasta atual que a gente definiu lá em cima, barra picos, barra, vamos chamar de inst jo.pico. O modo que vocês se lembram, write bytes. s f write, escrever bytes, bytes. pico.dump, aqui a gente vai colocar a instância João, inst jo, e o arquivo onde a gente vai escrever.

**[10:00]** Perfeito, o João aqui está dizendo que é NLE. E agora a gente vai ler, vamos ver se essa instância João lida também vai funcionar. Eu vou tirar aqui o print do João. Na verdade eu vou tirar toda a parte de escrita, porque a gente não está mais escrevendo, nem está mais criando essa instância João. Vocês podem ver agora o nosso código ele nem cria, não existe mais essa instância João. E eu vou ler a instância João. Agora vou copiar o código. read bytes, nova, ou melhor, para manter o mesmo padrão, int joão lida igual a pickle.node f.

**[10:59]** E agora a gente vai perguntar para o João quem sou eu. Vou limpar aqui, e vamos rodar. E olha lá, a gente tem aquela mesma instância da nossa classe que a gente tinha criado anteriormente, já tinha colocado dados nela, e a gente conseguiu salvar ela e reutilizá-la depois. Bem interessante isso, isso aqui pode ser muito útil. Por exemplo, vocês estão trabalhando com machine learning, e vocês tem um modelo que vocês otimizaram, e aquele modelo demorou horas para rodar, e agora ele já tem uma inteligência, porque ele já rodou os dados e já otimizou até certo ponto.

**[11:44]** Mas vocês querem garantir que não vão perder aquele modelo que está performando muito bem. O que vocês podem fazer? Pega aquele modelo e salva ele como pickle, e utiliza ele mais tarde. Vocês podem realmente salvar qualquer tipo de dado com pickle. Você pode salvar data frames, você pode salvar dicionários, lists que a gente já mostrou, classes customizadas que vocês mesmos criaram. Então vocês podem fazer bastante coisa com pickle. Espero que vocês tenham gostado, espero que vocês tenham aprendido algo novo, se não conheciam pickle, prazer, este é o pickle. E nos vemos na próxima aula.

---

← [Lendo e Escrevendo Json](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a05-lendo-e-escrevendo-json.md) · [Lendo e Escrevendo Arquivos XML](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a07-lendo-e-escrevendo-arquivos-xml.md) →
