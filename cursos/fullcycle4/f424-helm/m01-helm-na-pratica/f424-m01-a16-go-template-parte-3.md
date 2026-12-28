---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 16
titulo: "Go Template Parte 3"
duracao: "06:05"
status: transcrita
conteudo_id: 19111
video_id: "79d33714-5b37-4e4a-9dc1-33a457c0e59f"
temas: []
---

# Go Template Parte 3

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Go Template Parte 2](../m01-helm-na-pratica/f424-m01-a15-go-template-parte-2.md) · [Otimizando Template com Arquivo Values Yaml](../m01-helm-na-pratica/f424-m01-a17-otimizando-template-com-arquivo-values-yaml.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Dando continuidade aqui à nossa introdução sobre o Go Templates. Hoje a gente vai estar entendendo um pouquinho sobre o controle de fluxos. Então, o que que seria isso, né? A gente vai estar abordando aqui, bem em mente como a gente vai estar fazendo esse controle de fluxo, né? Porque é um assunto bem amplo, a gente teria que ter mais minutos aqui de curso, mas você pode fazer isso pelo menos de acordo com a documentação. Eu recomendo fortemente que você faça isso. Mas a gente consegue colocar condicionais com if, usar loops, no caso do for, e outras estruturas que acabam permitindo a gente ter um controle exatamente do que vai ser renderizado no final, ou com base numa condição. Então a gente vai estar focando ali no programa mais simples, que é o if -l, e para isso a gente vai estar abrindo aqui o nosso arquivo values, e vamos estar criando aqui um environment, uma propriedade chamada environment, e a gente vai colocar aqui como production.

**[01:00]** Certo? Então, com isso, a gente vai ter que fazer um if para que quando essa propriedade for production, ele renderize determinados valores. E como que a gente faz isso no YAML, né? A gente vai vir aqui em sandbox, eu vou estar pagando essas aqui, a gente não vai estar utilizando mais, e vamos estar abrindo a chave, if, diferente de wire de programação, O Realm não tem operadores. O operador aqui, no caso, trabalha como uma função. E nesse caso, ela se chama eq, que é de equals. Então, para que você faça da forma correta, em vez de dois iguais, não, aqui você utiliza a palavra eq, porque ele funciona como uma função. Por isso que ele vem na frente.

**[01:57]** E aqui, a gente vai estar puxando id values. É o environment. E vamos estar definindo aqui. Como production. O nosso valor. Então ele vai ter que pegar aqui dentro de values. E esse cara é production. Beleza? Mas aqui em sandbox. O que a gente precisa? Vamos fazer o seguinte. Vamos colocar aqui também o environment. E a gente vai estar fazendo o que? A gente vai estar pegando lá de values. Então aqui, independente do ambiente que for, ele sempre vai ter que vir para qualquer ambiente. Nesse caso, eu vou deixar ele fora.

**[02:51]** Esse cara eu vou deixar ele fora do IP, para ele sempre exibir qualquer ambiente. Aqui a gente vai falar que o build é production stable, na verdade. E seguindo a estrutura do if, aqui no Realm a gente precisa definir o fechamento dele com ifs. Que é, se for aquela condição, o que ele precisa fazer. Então, para isso, a gente vai estar fazendo aqui que o build e o ingress vão ser beta e o public ingress vai ser false.

**[03:39]** As labels Eu vou colocar nela daqui embaixo só Pra ficar mais legível pra gente e Aqui a gente precisa encerrar ele com end, isso é obrigatório, Essa é a estrutura do Helm Pra poder estar lidando com essa estrutura Condicional, então limpando o terminal e a gente vai fazendo o Helm em inglês Perceba que ele exibiu a nossa environment como produção, A nossa build como stable e O nosso public inverse como true. Então, se a gente voltar aqui e colocar como bad, a Gente consegue visualizar que ele é um Beta e que a public inverse é false.

**[04:40]** Mas perceba que ele ainda colocou duas linhas em branco, né? Então, lembra do problema que a gente comentou do traço, De ele criar uma linha em branco, a gente precisa fazer um trim disso. Como que a gente faz? Basicamente, a gente só colocar aqui o traço logo após a primeira chave, A segunda chave, não interna, Salvando e fazendo realmente um template, ponto. A gente já consegue ter a visualização aqui. Perfeitamente, do nosso YAML identado e na sequência. Perfeito? Por essa aula é isso. Existem muitos outros recursos que a gente consegue estar utilizando, Padrões de boas práticas para você estar trabalhando com o Helm. Eu sugiro que você pesquise para você se aprofundar e estar conhecendo mais.

**[05:28]** O objetivo aqui foi apresentar essa síntese básica nessas Três aulas de introdução ao GoTemplate para que Você possa estar experimentando e tá entendendo como é Que funciona ali a construção do seu chart. E, de novo, né, Fique à vontade ali pra tá fazendo essas pesquisas na documentação, fóruns, E tente ali aplicar o if-else No seu ambiente local pra que você Possa ali tá aprendendo e forçando cada vez Mais esse conhecimento que você tá adquirindo. Certo? Eu agradeço muito que você tenha assistido até essa aula.

---

← [Go Template Parte 2](../m01-helm-na-pratica/f424-m01-a15-go-template-parte-2.md) · [Otimizando Template com Arquivo Values Yaml](../m01-helm-na-pratica/f424-m01-a17-otimizando-template-com-arquivo-values-yaml.md) →
