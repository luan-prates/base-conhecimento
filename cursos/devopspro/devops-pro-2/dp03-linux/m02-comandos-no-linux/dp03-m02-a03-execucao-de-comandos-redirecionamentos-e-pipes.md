---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Comandos no Linux"
aula: 3
titulo: "Execução de comandos, Redirecionamentos e Pipes"
duracao: "06:02"
status: transcrita
conteudo_id: 15
video_id: "fac2aa66-9bbd-469d-9f8d-a161752f9518"
temas: []
---

# Execução de comandos, Redirecionamentos e Pipes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Comandos no Linux](dp03-m02-comandos-no-linux.md)

← [Comandos pra Arquivos e Diretórios](../m02-comandos-no-linux/dp03-m02-a02-comandos-pra-arquivos-e-diretorios.md) · [Como funciona os pontos de montagem no Linux](../m03-pontos-de-montagem/dp03-m03-a01-como-funciona-os-pontos-de-montagem-no-linux.md) →

## Transcrição

**[00:00]** Toda execução de comando no Linux gera uma saída. Ela pode ser a saída padrão, que é o stdout, o std-er, no caso de algum erro, e vai botar a saída de erro. E eu também tenho a entrada, que é o stdin, que é a minha entrada padrão. Quando eu digito aqui o comando, eu estou utilizando o stdin. E eu tenho alguns recursos no Linux que me ajudam a mudar um pouco esse redirecionamento de saída e entrada do Linux. Então agora a gente vai aprender como utilizar esses recursos para facilitar o nosso dia a dia e também aperfeiçoar, ou melhor, aprimorar os comandos que eu posso utilizar. O primeiro aqui é o Pipe. O Pipe faz a junção de comandos que eu posso utilizar o primeiro aqui é o pai teu pai tem que faz a junção de comandos do Linux aqui por exemplo eu tenho o ls-l onde eu tenho a listagem dos meus diretórios dos meus arquivos e aqui eu posso fazer uma brincadeira posso ver aqui ó ls-l utilizar o pipe para que para agrupar com o grep e filtrar aqui só arquivos que contém a palavra erro nome de arquivo contém a palavra erro então aqui ó eu tenho um erro.txt e o novo erro.txt então a combinação de comandos faz com que eu aprimore alguns recursos e tenha um resultado mais eficiente, uma saída mais eficiente do que eu estou ali querendo utilizar.

**[01:34]** A combinação do pipe com grep você vai utilizar bastante, porque você pode querer executar um comando e saber só os outputs que te interessam. Certo? Então esse pipe aqui ajuda muito para combinação de comandos. Eu tenho também o redirecionamento de escrita em diretório. Eu posso ver aqui, ó, ls-l e ao invés de executar ele e gerar uma saída para mim no meu console, que é o meu stdout padrão, eu posso vir aqui, ls-a e gerar uma saída num arquivo texto. Vamos ver aqui, saída.txt.

**[02:20]** Olha lá, não apareceu nada aqui no meu console, mas ele gerou aqui o saída txt se eu colocar aqui cat saída.txt ele vai listar aqui para mim a minha saída vai estar aqui os meus diretórios deixa eu até conferir aqui ah botei o "-a", quero o "-l", aqui no caso, cat saída, deixa eu ver aqui, opa, faz certo, ah, ls-l, faz certo que dá certo, agora sim, tá lá no meu arquivo. Só que você vê que ele fez a substituição.

**[03:08]** Eu dei um redirecionamento com o ls, tinha lá a listagem dos arquivos. Botei o ls-l na saída e ele deletou o que tinha antes. Ele fez a substituição. tinha antes, ele fez a substituição eu posso também colocar aqui o comando em que eu tenho dois sinais aqui de maior menor, cadê? cadê ele aqui? tá aqui eu colocando ls-l com dois símbolos ao invés de um só vamos ver agora ele vai, ah eu botei ls-l, vou botar aqui o ls novamente beleza, ele agora listou, só que ele também concatenou com o conteúdo anterior aqui no caso ficou até 2, porque eu executei o comando duas vezes mas tudo bem, mas aqui ele concatenou o conteúdo da saída, certo?

**[04:16]** e eu posso também fazer a mudança de redirecionamento do erro por exemplo se eu vir aqui mkdir e colocar kubedev barra teste o diretório já existia vamos ver aqui nos rf kubedev beleza vamos tentar criar agora lá não vai porque o diretório kubedev não existe mas eu não quero mostrar isso aqui no meu output eu quero botar um redirecionamento para um arquivo eu faço a mesma coisa aqui só que ao invés de utilizar só esse símbolo eu coloco um 2 na frente o 2 ele simboliza o redirecionamento do std-er. Então vem aqui, pá, opa fiz errado, faz certo dá certo. Vem aqui, aqui no final, 2, erro, erro.txt Beleza?

**[05:28]** Olha lá. Erro.txt Olha lá. Ele mostra para mim aqui o resultado. Por quê? Porque eu fiz o redirecionamento do std-e. Então, eu posso utilizar o pipe para combinar dois comandos, dois ou mais comandos, posso utilizar o sinal de maior menor para redirecionar o STD-IN ou STD-OUT e também utilizar o 2 maior menor para redirecionar o STD-R.

---

← [Comandos pra Arquivos e Diretórios](../m02-comandos-no-linux/dp03-m02-a02-comandos-pra-arquivos-e-diretorios.md) · [Como funciona os pontos de montagem no Linux](../m03-pontos-de-montagem/dp03-m03-a01-como-funciona-os-pontos-de-montagem-no-linux.md) →
