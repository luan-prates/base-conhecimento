---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Lendo diferentes tipos de arquivos"
aula: 5
titulo: "Lendo e Escrevendo Json"
duracao: "14:11"
status: transcrita
conteudo_id: 1228
video_id: "c53f2056-8f83-4e4e-ac09-7ec8134614f4"
temas: []
---

# Lendo e Escrevendo Json

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Lendo diferentes tipos de arquivos](da34-m03-lendo-diferentes-tipos-de-arquivos.md)

← [DESAFIO – Separando e Consolidando Planilhas](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a04-desafio-separando-e-consolidando-planilhas.md) · [Lendo e Escrevendo Arquivos Pickle](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a06-lendo-e-escrevendo-arquivos-pickle.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos a mais uma aula aqui do nosso curso, e nessa aula a gente vai tratar de arquivos Json, como ler e como escrever esses arquivos tão utilizados dentro da programação. Não sei se vocês já conhecem os arquivos Json, mas eles são muito utilizados para transferência de dados, principalmente na web, ou seja, em geral quando a gente cria uma API e vai fazer a transferência desses dados através de uma API, os dados vão ser transferidos por arquivos Json. Quando a gente consome uma API ou quando a gente cria uma API para enviar dados, eles provavelmente estarão em Json. Se nada disso for familiar para vocês, não tem problema, a gente tem outras aulas sobre APIs, que vocês vão aprender a consumir dados de APIs, e vocês vão ver o quão são utilizados esses arquivos Json.

**[00:46]** Aqui a gente também vai mostrar um pouco da estrutura, de como é que é estruturado um arquivo Json, para vocês também terem um entendimento maior, mas eu garanto que é algo necessário para todos os programadores. Todo programador em algum momento vai tratar com arquivos Json. Então vamos lá para o código. Então, eu coloquei aqui um arquivo Json já prontinho para vocês, vocês vão ver que o Json num código de Python não passa de uma string, tá? Como é que essa string é representada? Ela é muito similar ao dicionário de Python. Vocês podem ver, o formato de um dicionário, aqui tem suas keys, aqui tem uma key assinantes, tem outra key data extração, dentro dessa aqui tem uma lista, parece uma lista de dicionário, e com outros dicionários dentro. Claro que em Json isso aqui se chama Json, toda essa estrutura, as listas não se chamam listas, se chamam arrays, e outra coisinha diferente em relação ao Python é que o true, o verdadeiro, no Json é todo minúsculo, em Python o T inicial é maiúsculo, e o false é todo minúsculo.

**[01:51]** E no Python o F inicial é maiúsculo, tá bom gente? Então isso aqui nos demonstra, nos mostra que isso na verdade é um arquivo Json, não é uma lista, porque é uma string, não é o formato do dicionário, e porque há algumas outras características de Json. Beleza? Então a primeira tarefa que a gente vai ter aqui é a conversão desse Json que já está em memória, mas já está no formato string dentro do Python, vamos convertê-lo para um formato que o Python entende melhor e consegue manipular melhor, que no caso é dicionário. É uma função simples, não sei se vocês já viram aqui, tem o import Json, esse módulo Json é da biblioteca padrão de Python, então não precisa ser instalado, é só importar mesmo.

**[02:40]** Como é que a gente faz a conversão desse dataJson? Bem fácil, eu vou criar uma variável nova, dadoConvertido igual a Json.loads e o dataJson, vamos mostrar esse dado convertido. Está aqui, está convertido. Como é que eu sei que está convertido esse dado? Eu posso dar uma olhada no type dele, vamos primeiro mostrar o type do dado original, vamos ver, dataJson, depois eu quero mostrar o type do dado convertido, vamos ver, a ideia é que como não tem uma representação específica de Json em Python, ou seja, todo Json dentro da linguagem Python é visto como uma string, então a gente espera que o type disso seja uma string, mas quando esse dadoJson é convertido para um formato de Python, através dessa função Json.loads, daí sim a gente tem um tipo de dicionário, é isso que a gente espera do dado convertido, vamos ver se foi isso que ocorreu.

**[03:54]** E aí certinho, o primeiro dado original era uma string e agora o dado é um dicionário, a gente pode ver que o false ficou maiúsculo, ou seja, agora é um false já de Python, não é mais uma string, o true ficou maiúsculo, então é um booleano das variáveis que a gente aprendeu nos cursos iniciais. Perfeito, esse formato aqui, esse dado agora já está aprontado, e vocês podem ter percebido que, olha o data extração como ficou estranho aqui, a gente não consegue ler o cedilha, nem o a com o til, por que isso? Porque a standard output, o output padrão do Python, ele é informado ASCII, tabela ASCII de caracteres, não tem esse caracteres cedilha nem o a com o til, então ele não consegue mostrar.

**[04:40]** Vou mostrar uma forma rápida, por isso está comentado aqui, de como reconfigurar a output padrão do Python, eu tinha modificado a output padrão de entrada, mas é standard output, ou seja, output padrão, saída padrão, e agora a gente vai mudar da tabela ASCII para a tabela UTF-8. Esses tipos de encode de caracteres a gente não trata agora, a gente tem um pouco de material disso na nossa apostila, então vocês podem dar uma olhada, está lá junto com o lendo e escrevendo arquivos de texto, então podem dar uma olhadinha lá, e a gente tem também uns materiais adicionais se vocês quiserem entender um pouco mais sobre essas tabelas de encodificação e descodificação.

**[05:28]** Então aqui está o nosso dado de inserção, a gente está conseguindo visualizar ele certinho. Beleza, próximo passo, como é que a gente converte novamente um dicionário para JSON? É bem simples, vou tirar esses prints aqui e vou só manter o meu dado convertido, e vamos criar o dado desconvertido, vai ser JSON.dumps do dado convertido. O que eu vou querer ver? Vamos copiar esses prints aqui, mas agora primeiro eu quero ver o dado convertido, o type dele, que é esperado que seja um dicionário, depois esse dado desconvertido, como a gente já falou, em JSON não tem uma representação específica em Python, não tem um tipo de dado JSON em Python, então quando ele converte para JSON ele converte para uma string.

**[06:32]** E depois vamos printar esse dado desconvertido, está aqui, certinho o nosso dado, olha aqui, classe dict, dado convertido, dado desconvertido, o type dele é string, que é o que a gente esperava, e a gente printou. Vocês podem ver que também aqui a gente teve um probleminha na hora da conversão desses caracteres que necessitam de UTF-8, não estão em ASCII, pra gente garantir que ele consiga converter bem caracteres que não estão em ASCII, a gente pode utilizar o método ensureAskFalse, o parâmetro ensureAskFalse.

**[07:20]** E agora, certinho, converteu certo. Legal, mas olha como o nosso formato aqui estava mais fácil de ser visualizado antes, estava uma forma bem fácil de ler para um ser humano, isso aqui pra computador não importa se está o formato assim ou se está assim, porque pra ele ele se vira da mesma forma. Mas para nós, seres humanos, isso aqui é muito mais fácil de visualizar, e a gente quer facilitar a nossa vida, não dificultar. Como é que a gente faz pra ter essa identação bonitinha? A gente pode, no momento de dar o dumps, igual a 2, por exemplo.

**[08:06]** Já vou explicar o que é o 2. E olha, pode ver que agora a identação ficou bonita, como o arquivo original. O que esse 2 representa? Ele representa que a cada novo elemento aqui, qual é a identação que eu vou ter. Aqui que é um elemento novo eu vou ter 2 de identação. Daí pra um novo, entrou num array, vai ser 1, 2, 3, 4, que é 2 mais 2. Depois dentro desse array tem dicionários com novas keys, então ele vai fazer uma nova identação. Vai ser de 1, 2, 3, 4, 5, 6, sempre somando 2. Se eu colocasse 3 aqui, ficaria 1, 2, 3, 1, 2, 3, 4, 5, 6, sempre múltiplos de 3.

**[08:53]** E aí fica a gosto do freguês, o que vocês acharem que fica melhor pra visualização. Então podem utilizar qualquer ideia, geralmente eu uso o 2. Perfeito, primeira parte está feita, a gente consegue já ler e escrever esses arquivos JSON que estão em memória. Mas a gente não teve que ler ainda um arquivo que estava salvo dentro do disco do nosso computador. Que é o próximo passo que faremos a partir de agora. Então pessoal, pra fazer a leitura, a gente tem aqui um arquivo de exemplo. Na verdade é o mesmo arquivo, vocês podem ver. Aqui até vocês podem ver já como se escreve um arquivo JSON, caso um dia vocês queiram escrever ele nesse formato. Aqui a gente vai dar from pathlib import path, o nosso conhecido.

**[09:42]** Então pasta atual, path do file, parent. E agora nós vamos utilizar as coisas que vocês já viram. Json.load, load sem S. No exemplo anterior, quando a gente faz o load de Jsons que já estão na memória, já são strings do Python, é só loads com S.

**[10:47]** E agora a gente vai usar o load sem o S. Json.load f, vamos ver se funciona. Ele não achou o arquivo porque escrevi errado. Assinantes. Pronto, já conseguimos fazer o load do dado. Dado carregado igual Json.load f. A gente pode dar um print no type desse dado carregado. A gente espera que, como ele já está fazendo o load, esse dado seja um dicionário.

**[11:44]** Como é um dicionário, vocês já sabem que a gente pode manipular esse dicionário da forma que a gente faz com qualquer dicionário. Então, isso aqui eu acredito que esteja dominado. Aqui, por exemplo, peguei só aqui assinantes, que é aquela lista de assinantes. Beleza? Resolvido? Show! Então, como é que a gente faz agora para salvar um arquivo Json? Vamos pegar esse próprio dado carregado aqui, aproveitar ele. Acredito que vocês já vão saber a resposta, não vai ser muito difícil. If, open. Vamos copiar aqui.

**[12:34]** Assinantes, cópia. Cópia. O que a gente vai ter que colocar aqui? W. W. Json. Aqui vai ser Json. Dump. Primeiro o dado carregado, depois o arquivo onde ele vai ser feito dump. Assinantes, cópia. Vocês podem ver que não ficou com aquela identação legal, bonita.

**[13:21]** Então, o que a gente vai fazer é dar um indent. Indent igual a 2. Vamos lá. Já ficou bonito, mas ainda temos aquele probleminha de tabela ASCII. Então, vamos dar um insure ASCII falso. E certinho agora. Então, só cópia. A extração está escrita corretamente. Estamos com a indentação que facilita a visualização do Json. E é isto por essa aula.

**[14:07]** Espero que vocês tenham gostado e nos vemos na próxima.

---

← [DESAFIO – Separando e Consolidando Planilhas](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a04-desafio-separando-e-consolidando-planilhas.md) · [Lendo e Escrevendo Arquivos Pickle](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a06-lendo-e-escrevendo-arquivos-pickle.md) →
