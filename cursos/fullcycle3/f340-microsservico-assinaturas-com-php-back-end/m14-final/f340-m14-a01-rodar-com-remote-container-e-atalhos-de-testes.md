---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 1
titulo: "Rodar com remote container e atalhos de testes"
duracao: "05:08"
status: transcrita
conteudo_id: 13641
video_id: "7b143d87-b9b8-4d57-8274-0dc568ca0430"
temas: []
---

# Rodar com remote container e atalhos de testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Definir ação do listener do evento de criação de um novo usuário](../m13-eventos-de-dominio/f340-m13-a06-definir-acao-do-listener-do-evento-de-criacao-de.md) · [O que foi feito](../m14-final/f340-m14-a02-o-que-foi-feito.md) →

## Transcrição

**[00:00]** agora eu vou te passar um truque que é bem legal que é o seguinte a gente vai abrir o nosso projeto com um remote container o que isso quer dizer? a gente vai botar nosso projeto dentro de um próprio container o que facilita bastante a questão de testes então aqui é só pra mostrar essa dica que eu já mostrei nos cursos anteriores nos módulos anteriores e agora eu vou mostrar isso também aqui vamos lá mesmo projeto está aberto aqui normal, tudo ok toda vez que eu quero dar um teste eu tenho que vir aqui vou selecionar um container e por aí vai então eu tenho que selecionar um container docker compose e aqui eu rodo meus containers docker compose lembrando que também, dependendo de quando você estiver lendo esse curso as versões mais recentes do docker eu não preciso mais de acertar a versão enfim rodo aqui de novo, pronto, estou lá dentro e aqui eu rodo um composer teste que foi eles que a gente criou, o php artisan php artisan test, php artisan test pass o arquivo que eu quero testar enfim, assim a gente consegue rodar os testes é uma das maneiras, está ok, funcionou até o momento e está tudo certo outra maneira de rodar esse teste aqui eu posso, por exemplo ctrl shift p ou comand shift p você vai precisar por def container reopen in container, para isso você precisa da extensão do docker

**[01:42]** remote container, então você instala as extensões para liberar essa opção, as extensões do docker é importante ter todas elas para evitar problemas docker remote, ctrl shift p ou comand shift p você vai precisar por def containers reopen container ele pergunta se você quer adicionar um arquivo de configuração ou configuração no seu workspace, então a gente vai colocar essa segunda opção ele pergunta se a nossa configuração está onde eu posso estar dentro de uma definição de um arquivo de container dentro de um docker file ou docker compose qual container roda a nossa aplicação dentro do container app, ele pergunta se eu quero colocar alguma coisa ali dentro não precisa instalar nada mais aqui já está ok, tudo o que eu preciso reabrindo aqui agora a gente tem que falar qual é o workspace desse cara aqui, de barra var www que é onde roda o nosso projeto em si onde está o nosso código, então está abrindo aqui já abriu bonitinho ponto importante, a gente precisa reinstalar todas as extensões que eu vou utilizar aqui dentro também, então por exemplo vamos pesquisar aqui pegar pelas instaladas betterpatch, super instala ela essa aqui também essa aqui provavelmente você vai precisar instalar, como eu tenho instalado em outros containers provavelmente já arrastou para cá, enfim, você vai precisar reinstalar todas as extensões dentro do container como eu não instalei essa aqui dentro do meu container ele não tem ela, tem apenas no meu usuário, não neste projeto

**[03:22]** então é importante você instalar tudo aquilo que precisa aqui para mim já está ok tudo o que eu preciso e qual que é a grande cereja do bolo você pode cometer esses arquivos aqui depois qual que é a cereja do bolo aqui você vai vir no betterpatch que é aquela extensão que a gente está aqui essa você vai colocar esse betterpatch e aqui a gente consegue colocar atalhos, então você vai vir aqui dentro de file, dentro de code na realidade referências, settings ou configurações, dependendo de como é que você vai ir e tem essa opção aqui, você pode mudar as configurações ou os atalhos, vou vir nesse aqui aqui eu fuzo por better e olha que legal, para me rodar os testes em um arquivo então eu posso vir aqui e editar, basta vir aqui e colocar quais teclas eu quero editar, é sempre legal combinar teclas, para quando eu colocar essas teclas, rodar os testes então aqui é para rodar todos os meus testes rodar os testes, rodar o teste anterior, rodar o suite de testes e tem todos esses atalhos que eu posso configurar no meu caso eu deixei um cmd-shift-f para rodar em um arquivo e é isso para testar, vou vir aqui, pegar algum arquivo de teste rodar um teste, esse plano aqui cmd-shift-f, que é o comando que eu coloquei e voilá, veja que rodou todos os testes esse arquivo de forma ainda mais fácil, o que ajuda a gente bastante

**[05:04]** a rodar nossos testes, é isso aí e bora continuar

---

← [Definir ação do listener do evento de criação de um novo usuário](../m13-eventos-de-dominio/f340-m13-a06-definir-acao-do-listener-do-evento-de-criacao-de.md) · [O que foi feito](../m14-final/f340-m14-a02-o-que-foi-feito.md) →
