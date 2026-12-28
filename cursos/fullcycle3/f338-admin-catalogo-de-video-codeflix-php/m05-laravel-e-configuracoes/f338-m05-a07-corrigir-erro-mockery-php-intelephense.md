---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Laravel e configurações"
aula: 7
titulo: "Corrigir erro mockery php intelephense"
duracao: "06:21"
status: transcrita
conteudo_id: 7971
video_id: "80ae233e-041b-4708-b23c-cbb8bc7e530a"
temas: []
---

# Corrigir erro mockery php intelephense

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Laravel e configurações](f338-m05-laravel-e-configuracoes.md)

← [Acessar banco com mysql workbench](../m05-laravel-e-configuracoes/f338-m05-a06-acessar-banco-com-mysql-workbench.md) · [Criar model e migration de categoria](../m06-camada-de-infraestrutura-categoria/f338-m06-a01-criar-model-e-migration-de-categoria.md) →

## Transcrição

**[00:00]** Voltei do futuro para trazer uma solução que é extremamente importante, não uma solução de um problema, mas aqui um detalhe importante no nosso ambiente, nas nossas configurações. Nosso código de teste, nossos testes de unidade ali, especialmente onde a gente faz mock, eles não estão errados, estão corretos, estão ok, estão até funcionando, passando certinho. Mas, se a gente abrir aqui os nossos projetos, olhar aqui para os nossos testes, eu vou abrir aqui. Se eu olhar aqui, por exemplo, os nossos testes, estão também aqui dentro de um teste de unidade, por exemplo, um source, um source, desculpa, dentro de testes, agora sim, unity, passando dentro do domain, nossa entidade, aqui não tem nenhum mock, ok, veja aqui que não apresenta nenhum erro. Mas, se eu pegar um lugar que tem mock, como por exemplo, o nosso user aqui tem mock, então observe que está dando um erro aqui.

**[00:47]** E por que esse erro? Se a gente for dar o teste, obviamente o nosso teste está passando, senão está tudo ok. Então, se eu dar um ctrl-j aqui, dentro do nosso terminal, abrir o nosso remote container, olha que eu peguei a parte do teste, está passando tudo certinho, então veja que está tudo ok. Ok. E por que está dando este erro aqui? Isso aqui é por conta dessas extensões, se eu olhar aqui, as extensões, se eu pesquisar aqui por PHP, temos essas aqui, e essa extensão, no meu caso aqui, no meu ambiente, eu instalei ela tanto no meu VST code de forma geral, também instalei no meu remote container. Como a gente está trabalhando dentro dos containers, diretamente dentro dos nossos containers Docker aqui, essa extensão dá um bug.

**[01:32]** Tem uma solução para ela que eu achei no GitHub, nas agências do GitHub, no próprio documentação, ou seja, no próprio mockery, novamente o nosso teste, ou seja, lá dentro do mockery, tem uma solução, mas a solução é única e especificamente para o PHPStorm, não tem solução, pelo menos não a que eu encontrei, para o PHP, ou seja, para o VST code, o VST code não tem solução, a solução basicamente consiste em você ter um arquivo aqui na raiz do seu projeto, para fazer o mockery, ou seja, fazer essa extensão, entender que isso aqui não é um string, conforme está mostrando aqui, e sim um objeto, enfim. Então você que veja que não é um erro de código, mas é um erro que essa extensão não consegue trabalhar, e isso só acontece quando a gente instala essa extensão em remote container.

**[02:20]** No meu caso aqui, eu estou com ela instalada, por isso que ela aparece até nessa seção aqui de baixo, quer ver, vou tirar o filtro aqui, como ela já está instalada dentro do meu dev container, apareceu essa opção para mim, para o seu provavelmente vai aparecer isso, caso você não tenha feito a instalação dessa extensão dentro do teu remote container, eu vou mostrar a solução, porque a gente precisa dessa extensão sim, por exemplo, com ela eu consigo acessar uma classe, pressionando aqui o ctrl, vou nela, acessar uma classe, eu consigo resolver os importes, isso ajuda bastante. Existem algumas soluções para a gente resolver esse problema, uma das soluções possíveis, a gente pode vender direto na extensão, vou abrir de novo, posso ir na extensão, vender em configurações, posso vender direto as configurações dela, outra solução também, dá na mesma, só para mostrar como a gente chega na solução, você pode ir em file, temos aqui as preferências, e aqui nós temos as preferências do nosso projeto, as configurações do VSCode, presta bastante atenção, como eu já tinha dito antes, a gente tem as configurações de forma geral, user key, para o meu VSCode de forma geral, nesse caso a gente tem as configurações para Remote Container, que é aqui, e a gente tem Workspace, que é o ambiente que está rodando aqui o nosso Remote Container, e tem outras opções aqui também, como por exemplo, a gente pode criar um arquivo de configuração específico no projeto, a gente cria um diretório aqui .vscode no teu projeto, e aplica essa solução nele, com o ctrl B para fechar aqui, e aqui a gente pode vir em extensões, lembrando que eu vou aplicar ela para Remote Container, que é o que a gente está aqui, se eu quiser aplicar

**[04:00]** só no nosso projeto, posso aplicar aqui também, como eu disse, aqui a gente pode pesquisar pela nossa extensão, achar ela aqui, e se a gente procurar aqui, vai ter uma opção chamada Type Errors, e a gente tem que desabilitar ela, por que? Se você ler, vai ver que fala exatamente isso, porque ele não vai ficar verificando o tipo dos arquivos, ou seja, como ele entende que a gente está utilizando um objeto, mas ele não conseguiu entender que o marker que ele está retornando é um objeto e sim um string, então logo ele está alertando, olha, você está lidando com um string, mas como se fosse um objeto, então é um erro que ele está interpretando aqui, não é um erro, mas porque ele não consegue interpretar essa extensão, essa nossa lib, o marker, ok? Então para ficar mais fácil aqui, para a gente não ter que procurar essa opção, você vai pesquisar aqui por Type Errors, aqui, Type Errors, e você vai desabilitar isso daqui, lembrando, desabilitar para Remote Container, que é o que a gente está aqui, desabilitei, está tudo certo, ele não cria aqui o nosso diretor.vscode, porque eu fiz a extensão para o nosso ambiente Remote Container, se eu quisesse criar um local, você marcaria aqui, ele cria aqui um .vscode com essa opção, ou seja, ele desabilita o IntelliSense, que é a nossa extensão, o Diagnóstico de Erros, passando para FALSE, você pode ler aqui para ver os detalhes, que é exatamente aquilo que eu falei, ainda continuando no erro, certo?

**[05:32]** Fecho aqui, abro de novo, vejo aqui a paro de acusar esse erro, então a gente contornou esse erro. Outra opção também, existem várias opções que você pode fazer, eu poderia fazer essa biblioteca, ou seja, fazer essa extensão não funcionar dentro do diretório de testes, só que aí a gente perderia o autocomplete e tudo mais. A solução mais simples que eu encontrei foi justamente essa daqui, você desabilitar isso, lembrando, você pode desabilitar no projeto, como a gente fez aqui, depois eu vou deletar, ou simplesmente aqui em Remote Container, é o que eu preciso. Feito isso, resolveu-se o problema, entre as problemas, ou não o problema real, que a nossa aplicação está funcionando, mas a gente tira esse alert aqui, que incomoda bastante, pelo menos me incomoda bastante.

**[06:18]** Então é isso, e bora para as próximas aulas.

---

← [Acessar banco com mysql workbench](../m05-laravel-e-configuracoes/f338-m05-a06-acessar-banco-com-mysql-workbench.md) · [Criar model e migration de categoria](../m06-camada-de-infraestrutura-categoria/f338-m06-a01-criar-model-e-migration-de-categoria.md) →
