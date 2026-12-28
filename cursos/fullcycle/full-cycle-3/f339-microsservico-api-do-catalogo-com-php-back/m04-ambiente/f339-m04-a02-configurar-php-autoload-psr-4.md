---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Ambiente"
aula: 2
titulo: "Configurar php autoload psr 4"
duracao: "07:53"
status: transcrita
conteudo_id: 10806
video_id: "858d27c9-2600-4c99-b1e3-27f0d72d295b"
temas: []
---

# Configurar php autoload psr 4

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Ambiente](f339-m04-ambiente.md)

← [Setup docker](../m04-ambiente/f339-m04-a01-setup-docker.md) · [Instalar e configurar o pestphp](../m04-ambiente/f339-m04-a03-instalar-e-configurar-o-pestphp.md) →

## Transcrição

**[00:00]** então agora a gente vai fazer a nossa aplicação PHP rodar então o que a gente tem que fazer? a gente já definiu através do nosso arquivo de configuração do ngex que o nosso document foot, se você olhar aqui, está dentro de public então o barra var www onde montou os arquivos do nosso projeto e public é o diretório final. Então eu vou criar aqui na raiz do nosso projeto o nosso diretório public e um arquivo chamado index.php e aqui eu vou dar um info em phpinfo, completa todas as informações do php hospedas aqui pra gente, beleza? Então fiz isso, bem simples e agora então o que a gente vai fazer? Eu vou acessar o nosso container, dar um comand j ou ctrl j, já estou dentro do nosso container app, lembrar que eu estou utilizando o usuário não sudo, isso é importante para evitar erros de permissões, é simplesmente um adicional a mais, e aqui eu vou dar um composer init, para começar esse projeto aqui aí ele pergunta qual é o nosso package name, eu vou chamar ele aqui de usecycle uma só de app php, bem simples, posso dar uma descrição dizendo o que esse projeto faz a autora eu sou obrigado a informar, aí o autor você coloca o seu nome e o seu e-mail e aí e nesse formato aqui, lembrando que se eu colocar um formato diferente ele não vai aceitar aí eu vou fazer mais configurações aqui, versão mínima estável, posso deixar padrão

**[01:40]** padrão, aí ele pergunta se eu quero instalar alguma dependência, quero instalar algum require, por enquanto não, vou deixar um no, se eu quero instalar alguma dependência deve, por enquanto também não, a gente vai instalando pouco a pouco, passo a passo aí ele pergunta se eu já quero mapear aqui o nosso, fazer o autoload ps4 ou não eu vou fazer isso manualmente, ele pergunta se é isso mesmo, veja que é bem simples o nosso arquivo, vou confirmar, e pronto, gerou aqui o nosso composer.json, vou abrir esse arquivo vou confirmar aqui as informações, está aqui o nome do nosso projeto, os autores em require eu não dei nenhuma dependência, beleza, o que eu vou fazer aqui, eu já vou definir aqui o nosso autoload, o meu vscode que eu vou completar aqui, vou trabalhar com a ps4, com o espaço que ele me ajudou a completar, e eu vou mapear exatamente como a gente fez naquele outro OmnicuService, quero falar o mínimo possível dele para a gente focar só nisso daqui, vamos mapear aqui, o namespace core para o diretório source core, beleza, basicamente esse é o alias, o namespace alias para esse diretório, para não ter que colocar a source core toda vez, simplesmente core fica mais fácil, então core é para ter justamente o coração da nossa aplicação ok, beleza, aqui é simplesmente porque o meu vscode não entende essa palavra, ele vê que essa palavra é desconhecida, mas a configuração em si está ok vamos criar aqui onde vai ficar o nosso core, vamos criar aqui um source, vamos ter o nosso core, core maiúsculo, e aqui nós vamos ter um arquivo só para testar, uma classic

**[03:20]** só para testar o nosso autoload, example PHP, aqui a gente já define o namespace coloca o namespace, não precisa colocar source core, só simplesmente core, como ele está na raiz, coloca só o core, e tem nossa class chamada example, e nessa class eu vou ter um método aqui que retorna uma string beleza, bem simples mesmo, nossa classe aqui para testar já está criada, e vamos ver agora a nossa brincadeira, o que vai acontecer, então a gente já definiu a estrutura inicial da classe, só para testar o namespace, nosso autoload, etc, e o que a gente vai fazer agora?

**[04:19]** eu vou vir aqui no nosso public, aqui no nosso index, e primeiramente eu vou rodar isso aqui só para ver o que acontece, antes de qualquer coisa eu vou vir aqui, dar um composer install só para criar o nosso vendor e tudo mais, perfeito, não tinha nada para instalar, criou o nosso composer.loc, está aqui bonitinho, e vamos testar isso aqui, deixa eu abrir o nosso navegador, vou colocar o host na porta 88, que é a porta que a gente mapeou do nginx aqui, 88 só, está aqui, welcome nginx, mas olha só, tem alguma configuração errada naquele arquivo que a gente mapeou do nginx, por que? porque ele não sobrescreveu colocando esse arquivo aqui, deixa eu conferir aqui no nosso docker composer, vamos corrigir isso, docker nginx default.conf, está certo, docker nginx default.conf, é isso que tem que ficar dentro de docs, aqui eu coloquei nginx, então mapeou para um arquivo, para um diretório diferente, nginx.conf, agora sim, o que a gente faz?

**[05:31]** vou dar um ctrl j aqui, posso sair do nosso container app, vou dar um docker compose novamente e vou passar o --build para reconstruir, vou ver que dá um erro, está dando um erro aqui, o que eu vou fazer? vou dar um docker compose, posso seletar todos os containers aqui e vou subir de novo, o meu arquivo mapeado, eu pedi também simplesmente um restart, daria certo também, aí subiu de novo, sem problema, e agora se eu volto aqui, vamos ver, olha só, agora deu certo, um detalhezinho simples ali, e aqui eu tenho todas as configurações do PHP, beleza, então deu certo, corrigiu este bug, e agora então vamos testar aqui o nosso autoload, para isso eu vou dar aqui um require, require-ons, vou pegar aqui o dir, para pegar o pf atual, vou concatenar aqui, um barra, vou subir um nível, já que eu estou dentro de public, subo um nível, agora eu estou dentro aqui do nosso, aqui do mesmo nível do projeto, vou entrar dentro de vendor, e vou pegar o nosso autoload php, vendor, e aqui eu pego o nosso autoload php, e agora isso significa que eu já posso testar o nosso autoload da psr4, então vou dar aqui um example, receive new example, e aqui eu vou chamar a nossa, vou dar um vardamp, chamando aqui o nosso example, o método, não sei qual

**[07:15]** o nome que eu coloquei lá, deixa eu ver aqui, example, o nosso método 6, 6, perfeito, ele retorna no string, e aqui eu estou simplesmente testando aqui o nosso psr4, vou dar aqui o atualizo, e está aqui, imprimiu o string, exatamente como eu preciso, então a nossa aplicação PHP em si já está funcionando, a gente já tem o nosso core mapeado, e é mais ou menos esse caminho que a gente precisa, obviamente agora a gente precisa da instalação de algumas ferramentas, de algumas coisas a mais, que a gente vai precisar ao longo do nosso projeto, e é isso aí, e bora para a nossa próxima aula.

---

← [Setup docker](../m04-ambiente/f339-m04-a01-setup-docker.md) · [Instalar e configurar o pestphp](../m04-ambiente/f339-m04-a03-instalar-e-configurar-o-pestphp.md) →
