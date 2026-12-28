---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 9
titulo: "Corrigir configurações do pestphp"
duracao: "06:14"
status: transcrita
conteudo_id: 11150
video_id: "0d705567-872c-4396-ba48-1b5160613b02"
temas: []
---

# Corrigir configurações do pestphp

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Criar uma exception personalizada no projeto entitynotfound](../m09-infra/f339-m09-a08-criar-uma-exception-personalizada-no-projeto.md) · [Inversão de dependências no repositório de categoria](../m09-infra/f339-m09-a10-inversao-de-dependencias-no-repositorio-de.md) →

## Transcrição

**[00:00]** E agora, o que que a gente precisa fazer, resolver aqui que faltou no nosso projeto? É conferir a questão da cobertura de testes, que não quer dizer muita coisa, como já mostrei em módulos anteriores, em capítulos anteriores, e que às vezes tem que estar falando de cobertura de testes, mas a gente não testou todas as possibilidades possíveis. Mas, querida, a gente não pode satisfar alguma, algumas classes aqui que são bem importantes para o nosso projeto, sem testes. Então, vou dar um ctrl-j aqui, abrir o terminal, e pegar aqui o nosso vendor, bin, nosso test, e faço aqui um coverage. Ele deu uma série de, não de erros, mas de alerts, de coisas que não tem testes.

**[00:46]** Por que que tem esses erros aqui, falando que não tem testes? Porque ele está olhando a cobertura de testes, está dentro do módulo app. E o core da nossa aplicação, a gente deixou dentro de source, que é onde, efetivamente, a gente tem que lidar com questões de cobertura de testes, que é o que realmente importa para a gente. Onde está o core da nossa aplicação? Seja em relação aos erros aqui, todos os nossos testes estão passando, isso é importante também, mas a cobertura de testes está apontando para outro diretório. O que que faltou fazer aqui? Enviar o nosso arquivo php-unit, nesse carinhado aqui, e aqui, nessa parte source, include, aqui a gente passa quais diretórios, qual o final dos arquivos, seja extensão, pode falar que todos os nossos arquivos estão com um sufixo teste, enfim. No caso, estou falando, simplesmente, pega todos os arquivos que terminam com a extensão.php, obviamente, e está apontando para o diretório app.

**[01:36]** No nosso caso, eu preciso estar apontando para o end source, core, só isso. O console roda aqui de novo. Vendor, bin, test, override. Agora ele faz o nosso override, e veja que está encaminhado. Agora, no caso da nossa classe, que não tem testes ainda, que agora é o nosso próximo passo, é justamente o nosso categoria repositor, o resto tudo tem uma cobertura de testes muito bem feita. Essa porcentagem dele aqui ficou até meio bizarra, porque, observa, todas as nossas tem uma cobertura de 100% de testes, que a gente realmente fez essa cobertura, mas essa aqui, pois não tem nada, ele jogou o índice nosso lá para 58. Acho que, proporcionalmente, aqui ficou estranho.

**[02:21]** Enfim, é nesse ponto que a gente tem que trabalhar agora. A gente corrigiu isso aqui, essa configuração. Uma outra configuração que eu vou fazer também, que é importante, é que, veja que está dando uns warnings, e eu já vou corrigir esse warning também, já para matar essa questão de teste. Veja o que ele está falando aqui. Eu estou importando o mockray, que mostra onde eu importei esse cara, nesse arquivo aqui, mas eu não preciso importar isso, porque ele já faz esse importe automático. Como você vê aqui, com o ctrl, ele já traz aonde está. Veja, trouxe esse cara, não preciso, vou remover isso, vai continuar passando da mesma forma. Tem esse outro erro aqui também, que eu já vou corrigir ele agora. Não é um erro em si, porque o código está funcionando, mas o vstcode aqui não consegue interpretar esses métodos do mockray.

**[03:06]** Então, o que a gente pode fazer? Abre o vstcode e simplesmente ignora isso. Mostramos a alternativa, desabilitamos os testes para o nosso módulo de testes. Mas, outra alternativa é vir aqui em file, a gente pode vir em configurações, preferências, configurações, aqui a gente vai filtrar pela nossa extensão. Então, ctrl-B aqui, para ficar mais fácil de ver. A gente vai pescar pela nossa extensão. Essa daqui. Pegar todas as configurações dela, então você filtra por Intelificência. E aqui nós temos uma opção de erros para métodos indefinidos.

**[03:52]** Ele dá o diagnóstico de erro para métodos indefinidos. Então, a gente simplesmente vem aqui e desmarca essa opção e resolveu para a gente o nosso problema. Só isso e nada mais. Aqui ainda continua o erro. Fechei o arquivo, ctrl-shift-3, abri de novo. Não tem o erro mais. Beleza? Aqui tem um outro erro também, a gente poderia desabilitar lá, mas... Porque... Não encontrei o stdclass. O stdclass também importa esse cara automático. Agora eu tenho a opção de importar esse cara. Ode não importa ele, porque ele importa o stdclass automático, que é o que a gente acabou de tirar. Mas, se eu importo ele, ele fica lixeando. Aí fica até o seu critério.

**[04:38]** Então, eu só volto aqui ao nosso mockery. O mockery já importou. Vamos importar o nosso stdclass. Vamos ver se tem algum erro. Beleza? Vou remover esse stdclass, já que ele importa automático. E vamos ver os outros erros que ele tem aqui. Ctrl-J, vem aqui em cada um. A gente tem que importar mais mockery. Removo isso. Salvo. Vamos para o próximo. Resolvido. Vamos ver se tem mais algum mockery. Não precisa importar esse stdclass, como ele está dizendo aqui.

**[05:26]** Beleza. Vamos abrir todos aqui, para ver se tem erro ainda. DateTime também não precisa importar. Vamos ver se tem mais algum. E vamos rodar os testes de novo. Vamos ver se tem algum warning aqui agora. Nenhum warning mais. Então, a gente removeu todos aqueles warnings do test. Está passando tudo certinho. Está tudo bonitinho os nossos testes. E a gente jogou agora a nossa jogabilidade. A gente jogou a nossa jogabilidade. E a gente jogou agora os olhos das configurações para dentro do source core.

**[06:11]** Onde realmente tem que ficar. E vamos para a próxima aula.

---

← [Criar uma exception personalizada no projeto entitynotfound](../m09-infra/f339-m09-a08-criar-uma-exception-personalizada-no-projeto.md) · [Inversão de dependências no repositório de categoria](../m09-infra/f339-m09-a10-inversao-de-dependencias-no-repositorio-de.md) →
